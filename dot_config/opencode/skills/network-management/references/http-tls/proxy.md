# proxy — see which route libproxy selects for a URL

For an application that uses **libproxy**, run `proxy https://web.example.net/health` in the same user session. A proxy URI indicates an intermediary; `direct://` indicates a direct choice. Automatic proxy configuration may need to fetch a PAC file or resolve names. This lookup selects a route; it does not send an HTTP health request or prove reachability of the proxy or origin.

If the application reports `407`, check the intended proxy and its authentication policy; an origin `401` is different. Compare the route with the application's actual settings. Curl and Wget may instead use their own proxy environment/configuration. `PX_DEBUG` gives backend detail if needed, but may expose internal URIs; do not copy full output into a report.

Local reference: `proxy(8)` from `libproxy`.
