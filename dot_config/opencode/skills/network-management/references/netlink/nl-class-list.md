# nl-class-list

Lists the scheduling classes on an interface. For a first look without collecting every interface:

```sh
nl-class-list --dev=lo --stats
```

Match the class's handle and parent against `nl-qdisc-list --dev=lo --recursive`. A classless root qdisc can be present even when this class list is empty. Statistics are cumulative where supplied; compare the same class in two samples to see which traffic class is accumulating bytes.
