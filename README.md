# Seven Outfits By The Door

Entry for make.fun bounty "One Line From Your Suitcase After the Trip"
(`u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d`).

`main.py` writes one line spoken by the suitcase to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (default `/output`), UTF-8, one line, 1-160 characters.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/suitcase-out python3 -P -s main.py
cat /tmp/suitcase-out/entry.txt
```
