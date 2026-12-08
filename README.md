# One Sentence That Fixes Coding Agents

[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/imusic-487/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/imusic-487/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before calling a library function you have not seen in this codebase, open the installed library and quote its exact signature; otherwise do not call it.

153 characters. It targets a real failure mode — agents hallucinating library APIs from memory — and closes the loop the agent would otherwise skip: check the real library and quote the exact signature before calling, or do not call it. It is written to paste unchanged into a system prompt or `CLAUDE.md`.

## Run

`main.py` is deterministic, uses only the Python 3.13 standard library, and needs no network. It writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), falling back to `output/` beside the script only on `OSError`. A built-in gate rejects anything that is not UTF-8, a single sentence, or 1–200 characters.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
