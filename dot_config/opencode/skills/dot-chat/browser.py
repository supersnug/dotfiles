"""Interact only with the ChatGPT web UI in a dedicated Chromium profile."""

from contextlib import contextmanager
import fcntl
import json
import os
import shutil
import sys
import time
from urllib.parse import urlsplit

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait

from exchange import HOME, save


THREADS = HOME / "threads.json"
PROFILE = HOME / "chromium"
EDITOR = '#prompt-textarea, textarea[data-testid="composer-text-input"], [contenteditable="true"][role="textbox"]'
SEND = 'button[data-testid="send-button"], button[aria-label="Send prompt"], button[aria-label="Send message"]'
TURNS = "[data-message-author-role]"


def threads():
    return json.loads(THREADS.read_text()) if THREADS.exists() else {}


def validate_url(url):
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or parsed.netloc != "chatgpt.com"
            or parsed.path.rstrip("/") in ("", "/auth", "/login", "/c")
            or parsed.path.startswith(("/auth/", "/share/", "/api/"))):
        raise SystemExit("Select your own main Dot conversation at a specific https://chatgpt.com/ URL.")
    return url


def verification_page(driver):
    return driver.execute_script("""
        const title = document.title.trim().toLowerCase();
        return title.startsWith('just a moment') || title === 'security verification' ||
            !!document.querySelector('iframe[src*="challenges.cloudflare.com"]') ||
            (!document.querySelector(arguments[0]) &&
             /verify you are human|performing security verification|checking your browser/i
                 .test(document.body?.innerText.slice(0, 2000) || ''));
    """, EDITOR)


def wait_for_composer(driver, url, graphical):
    def ready(d):
        return d.current_url == url and any(e.is_displayed() for e in d.find_elements("css selector", EDITOR))

    def signing_in(d):
        target = urlsplit(d.current_url)
        return target.hostname == "auth.openai.com" or (
            target.hostname == "chatgpt.com" and target.path.startswith("/auth/")
        )

    try:
        WebDriverWait(driver, 20).until(lambda d: ready(d) or signing_in(d) or verification_page(d))
        if ready(driver):
            return
        if not graphical:
            raise SystemExit("ChatGPT requires sign-in or browser verification. Run the bridge on the graphical desktop. "
                             "No message was sent.")
        print("Complete ChatGPT sign-in or verification in this Chromium window. If you land on the home "
              "page, open your selected Dot. Leave the window open; the bridge will continue automatically.",
              file=sys.stderr, flush=True)
        WebDriverWait(driver, 300).until(ready)
    except TimeoutException:
        if signing_in(driver):
            raise SystemExit("ChatGPT sign-in was not completed in the bridge window. No message was sent.")
        if verification_page(driver):
            raise SystemExit("ChatGPT verification is still pending. No message was sent.")
        if driver.current_url != url:
            raise SystemExit("ChatGPT left the selected Dot URL. Check sign-in and rebind the conversation. "
                             "No message was sent.")
        raise SystemExit("The selected Dot URL loaded, but no supported message box appeared. "
                         "No message was sent.")


@contextmanager
def chromium(*, interactive=False):
    HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (HOME / "browser.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        options = webdriver.ChromeOptions()
        options.binary_location = shutil.which("chromium")
        # Use the same desktop keyring as ordinary Chromium when reopening the profile.
        options.add_experimental_option("excludeSwitches", ["password-store"])
        graphical = bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))
        if interactive and not graphical:
            raise SystemExit("Run setup.sh in a terminal on the graphical desktop.")
        if not graphical:
            options.add_argument("--headless=new")
        for arg in ("--remote-debugging-pipe", "--disable-background-networking",
                    "--window-size=1280,960", f"--user-data-dir={PROFILE}"):
            options.add_argument(arg)
        driver = webdriver.Chrome(service=Service(shutil.which("chromedriver")), options=options)
        try:
            driver.set_page_load_timeout(35)
            yield driver, graphical
        finally:
            driver.quit()


@contextmanager
def page(url):
    validate_url(url)
    with chromium() as (driver, graphical):
        driver.get(url)
        wait_for_composer(driver, url, graphical)
        yield driver


def bind(name, url=None):
    if url is not None:
        with page(url):
            save(THREADS, {**threads(), name: url})
        return
    if not sys.stdin.isatty():
        raise SystemExit("Interactive binding needs a foreground terminal; run setup.sh on the desktop.")
    with chromium(interactive=True) as (driver, graphical):
        driver.get(threads().get(name, "https://chatgpt.com/"))
        while True:
            input("Sign in if prompted, open your Dot conversation, and leave it open. "
                  "Press Enter here when you can see its message box: ")
            matches = []
            challenged = False
            for tab in driver.window_handles:
                driver.switch_to.window(tab)
                target = urlsplit(driver.current_url)
                if target.hostname in ("chatgpt.com", "auth.openai.com") and verification_page(driver):
                    challenged = True
                    continue
                if (target.scheme == "https" and target.netloc == "chatgpt.com"
                        and target.path.startswith("/dots/") and target.path.strip("/") != "dots"):
                    matches.append(tab)
            if len(matches) == 1:
                break
            if not matches and challenged:
                raise SystemExit("ChatGPT is still showing human verification. No binding was saved. "
                                 "If verification repeats, stop setup and check Dot in your normal browser.")
            print("Open exactly one Dot conversation tab in the setup browser; "
                  "close any extra Dot tabs and try again.")
        driver.switch_to.window(matches[0])
        url = validate_url(driver.current_url)
        wait_for_composer(driver, url, graphical)
        if input(f"Bind this open Dot conversation ({urlsplit(url).path}) as {name}? [y/N] ").lower() != "y":
            raise SystemExit("Binding cancelled.")
        if driver.current_url != url:
            raise SystemExit("The selected tab changed before confirmation; no binding was saved.")
        save(THREADS, {**threads(), name: url})
        # Test the actual reader in the window the user verified, before quitting it.
        try:
            result = history(driver, url, 1, None, False)
        except TimeoutException:
            print("Binding saved. No transcript rows appeared in this verified window. "
                  "If the conversation contained messages, the reader did not recognize them.",
                  file=sys.stderr)
        except (SystemExit, WebDriverException) as exc:
            reason = str(exc) if isinstance(exc, SystemExit) else type(exc).__name__
            print(f"Binding saved, but the verified-window history check failed: {reason}", file=sys.stderr)
        else:
            print(f"Verified-window history check: {len(result['messages'])} message(s) read. "
                  "No message text printed; no new browser launched.", file=sys.stderr)


def one_visible(driver, selector):
    elements = [e for e in driver.find_elements("css selector", selector) if e.is_displayed()]
    if len(elements) != 1:
        raise SystemExit("Could not identify a unique visible Dot control; no click attempted.")
    return elements[0]


def prepare(driver, url):
    editor = one_visible(driver, EDITOR)
    if driver.current_url != url or driver.execute_script(
        "return (arguments[0].value ?? arguments[0].innerText).trim()", editor
    ):
        raise SystemExit("Dot URL changed or the selected conversation has an unsent draft.")
    return editor


def submit(driver, url, editor, text, marker):
    # Insert multiline text without synthesizing an Enter keypress.
    written = driver.execute_script("""
        const [url, el, text] = arguments;
        if (location.href !== url || (el.value ?? el.innerText).trim()) return false;
        el.focus();
        if (el.tagName === 'TEXTAREA') {
            document.execCommand('insertText', false, text);
        } else {
            text.split('\\n').forEach((line, i) => {
                if (i) document.execCommand('insertLineBreak');
                if (line) document.execCommand('insertText', false, line);
            });
        }
        return (el.value ?? el.innerText).trimEnd() === text.trimEnd();
    """, url, editor, text)
    if not written:
        raise SystemExit("Could not verify the draft. Inspect it; no send click attempted.")
    button = one_visible(driver, SEND)
    if not button.is_enabled() or driver.current_url != url:
        raise SystemExit("Send is unavailable on the selected Dot page; no click attempted.")
    button.click()
    WebDriverWait(driver, 20).until(lambda d: d.current_url == url and d.execute_script("""
        return [...document.querySelectorAll('[data-message-author-role="user"]')]
            .some(el => el.innerText.includes(arguments[0]));
    """, marker))


def snapshot(driver, url, direction=None):
    return driver.execute_script("""
        const [url, direction, turns] = arguments;
        if (location.href !== url) throw Error('Dot URL changed');
        const nodes = [...document.querySelectorAll(turns)].filter(e => e.getClientRects().length);
        const first = nodes[0];
        let scroller = first?.parentElement;
        while (scroller && !(scroller.scrollHeight > scroller.clientHeight &&
                /auto|scroll/.test(getComputedStyle(scroller).overflowY))) scroller = scroller.parentElement;
        scroller ??= document.scrollingElement;
        if (direction === 'bottom') scroller.scrollTop = scroller.scrollHeight;
        if (direction === 'older') scroller.scrollTop -= Math.max(100, scroller.clientHeight * .8);
        return {top: scroller.scrollTop <= 1, rows: nodes.map(el => ({
            id: el.dataset.messageId || el.closest('[data-message-id]')?.dataset.messageId
                || el.closest('[data-testid^="conversation-turn-"]')?.dataset.testid,
            role: el.dataset.messageAuthorRole, text: el.innerText
        }))};
    """, url, direction, TURNS)


def history(driver, url, limit, before, replies):
    snapshot(driver, url, "bottom")
    WebDriverWait(driver, 10).until(lambda d: snapshot(d, url)["rows"])
    deadline = time.monotonic() + 120
    ordered = []
    seen = set()
    top_since = None
    while time.monotonic() < deadline:
        frame = snapshot(driver, url)
        rows = frame["rows"]
        if any(not row.get("id") for row in rows):
            raise SystemExit("The Dot page does not expose stable message anchors. Cannot page reliably.")
        older = [row for row in rows if row["id"] not in seen]
        ordered = older + ordered
        seen.update(row["id"] for row in older)
        ids = [row["id"] for row in ordered]
        if not before or before in seen:
            end = ids.index(before) if before else len(ids)
            candidates = [r for r in ordered[:end] if not replies or r["role"] == "assistant"]
            if len(candidates) > limit:
                batch = candidates[-limit:]
                return {"messages": batch, "older_cursor": batch[0]["id"]}
        if frame["top"]:
            if older or top_since is None:
                top_since = time.monotonic()
            if time.monotonic() - top_since > 2:
                if before and before not in seen:
                    raise SystemExit("Cursor not found in this thread's visible history.")
                return {"messages": candidates[-limit:], "older_cursor": None}
        else:
            top_since = None
        snapshot(driver, url, "older")
        time.sleep(.25)
    raise SystemExit("History did not finish loading; no incomplete page returned.")
