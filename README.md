[![profile views](https://komarev.com/ghpvc/?username=zips&label=profile%20views&color=0e75b6&style=flat)](https://github.com/zips)

I build tools for AI agents and for the people who run websites. Tested, documented and ready to use.

<!-- stats:start -->
**478 commits** across **40 public projects**, written in Python, TypeScript, Go, Rust, Java, R, Haskell, Shell, Kotlin, Zig, C#, Lua, C++, PHP, Ruby and C.
<!-- stats:end -->

**Start here**

- [seo-mcp](https://github.com/zips/seo-mcp): gives Claude Code, Cursor and other agents real SEO checks through MCP
- [customai](https://github.com/zips/customai): your own AI assistant that answers from your documents, on a local or hosted model
- [mcpcheck](https://github.com/zips/mcpcheck): tests any MCP server from the command line and shows what a model will see
- [llmjson](https://github.com/zips/llmjson): gets valid JSON out of any LLM reply, including ones cut off mid-answer
- [promptcheck](https://github.com/zips/promptcheck): regression tests for prompts, for any model or provider
- [promptlint](https://github.com/zips/promptlint): catches broken tags, leftover placeholders and contradictions in prompts, also as a GitHub Action
- [jsonlkit](https://github.com/zips/jsonlkit): checks, dedupes and splits fine-tuning datasets, one 300 KB binary
- [llmledger](https://github.com/zips/llmledger): a local proxy that shows what every OpenAI and Anthropic call costs, by model, tag and day
- [evalstats](https://github.com/zips/evalstats): tells you whether model B really beats model A on your eval, or it is noise
- In your browser, nothing to install: [chat dataset checker](https://zips.github.io/chatjsonl/), [UTM link builder](https://zips.github.io/utmkit/) and [cron expression explainer](https://zips.github.io/cronplain/)

**Built with**

<!-- languages:start -->
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?logo=rust&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?logo=openjdk&logoColor=white)
![R](https://img.shields.io/badge/R-276DC3?logo=r&logoColor=white)
![Haskell](https://img.shields.io/badge/Haskell-5D4F85?logo=haskell&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-4EAA25?logo=gnubash&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?logo=kotlin&logoColor=white)
![Zig](https://img.shields.io/badge/Zig-F7A41D?logo=zig&logoColor=white)
![C#](https://img.shields.io/badge/C%23-512BD4?logo=dotnet&logoColor=white)
![Lua](https://img.shields.io/badge/Lua-2C2D72?logo=lua&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white)
![PHP](https://img.shields.io/badge/PHP-777BB4?logo=php&logoColor=white)
![Ruby](https://img.shields.io/badge/Ruby-CC342D?logo=ruby&logoColor=white)
![C](https://img.shields.io/badge/C-A8B9CC?logo=c&logoColor=white)
<!-- languages:end -->
![Next.js](https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&logoColor=white)
![React](https://img.shields.io/badge/React-087EA4?logo=react&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-5FA04E?logo=nodedotjs&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-servers-6E56CF)

**Latest releases**

<!-- releases:start -->
- [evalstats 0.1.0](https://github.com/zips/evalstats/releases/tag/v0.1.0)
- [llmledger 0.1.0](https://github.com/zips/llmledger/releases/tag/v0.1.0)
- [gitmsg 0.1.0](https://github.com/zips/gitmsg/releases/tag/v0.1.0)
- [jsonlkit 0.1.0](https://github.com/zips/jsonlkit/releases/tag/v0.1.0)
- [llmquota 0.1.0](https://github.com/zips/llmquota/releases/tag/v0.1.0)
- [promptbook 0.1.0](https://github.com/zips/promptbook/releases/tag/v0.1.0)
- [promptlint 0.1.0](https://github.com/zips/promptlint/releases/tag/v0.1.0)
- [customai 0.1.0](https://github.com/zips/customai/releases/tag/v0.1.0)
<!-- releases:end -->

**AI and agents**

| Project | What it does | Language |
| --- | --- | --- |
| [customai](https://github.com/zips/customai) | Make your own AI assistant from your documents and chat with it in the browser, on Ollama or any OpenAI-compatible API | Python |
| [seo-mcp](https://github.com/zips/seo-mcp) | MCP server that lets AI agents inspect a page, trace redirects and check robots.txt | TypeScript |
| [mcpcheck](https://github.com/zips/mcpcheck) | Tests an MCP server from the command line: lists its tools, catches broken definitions and shows their context cost | Go |
| [memory-mcp](https://github.com/zips/memory-mcp) | MCP server that gives agents a long-term memory in one plain file on your machine | TypeScript |
| [llmjson](https://github.com/zips/llmjson) | Gets valid JSON out of an LLM reply: strips the chatter, repairs mistakes, closes cut-off output | Python |
| [gbnfkit](https://github.com/zips/gbnfkit) | Checks, tests and generates llama.cpp grammars: exact errors, runaway-whitespace checks, JSON Schema to GBNF | Haskell |
| [llmstream](https://github.com/zips/llmstream) | Reads streaming LLM responses without an SDK: events, text and tool calls put back together | Python |
| [llmledger](https://github.com/zips/llmledger) | Logs the tokens, cost and latency of every LLM call through a local proxy, with daily budgets and reports | C# |
| [llmquota](https://github.com/zips/llmquota) | Rate limits for LLM apps in Redis or Valkey: requests and tokens per user, shared by every server | Lua |
| [llmretry](https://github.com/zips/llmretry) | Retries LLM API calls only when it helps: rate limits and server errors, with backoff and Retry-After | Python |
| [llmcache](https://github.com/zips/llmcache) | Caches LLM calls on disk so the same prompt is never paid for twice | Python |
| [toolspec](https://github.com/zips/toolspec) | Turns a Python function into a tool definition for OpenAI-style and Anthropic-style APIs, and runs the call | Python |
| [promptcheck](https://github.com/zips/promptcheck) | Regression tests for prompts: run cases against any command and fail when answers slip | Go |
| [promptlint](https://github.com/zips/promptlint) | Lints prompts and templates: unclosed tags, unfilled variables, hidden characters, leaked keys, conflicting instructions | Ruby |
| [promptbook](https://github.com/zips/promptbook) | A self-hosted prompt library for a team: fill-in variables, version history with diffs, an API and a CLI | PHP |
| [jsonlkit](https://github.com/zips/jsonlkit) | Checks, describes, dedupes and splits JSONL datasets without train/test leaks, fast | Zig |
| [chatjsonl](https://github.com/zips/chatjsonl) | Checks chat datasets for fine-tuning in the browser: shows every conversation and every format error | Next.js, React |
| [gitmsg](https://github.com/zips/gitmsg) | Writes your commit message from the staged diff with a local or hosted LLM, and refuses to send secrets | Shell |
| [inboxtriage](https://github.com/zips/inboxtriage) | Sorts a support inbox with an LLM: category, priority, summary and draft reply, with a fallback when the model fails | Python |
| [hybridsearch](https://github.com/zips/hybridsearch) | Hybrid search for RAG: BM25 and embeddings merged with reciprocal rank fusion, runs on Android | Kotlin |
| [vecsearch](https://github.com/zips/vecsearch) | Nearest-neighbour search over embeddings in one C header, no vector database needed | C |
| [neardup](https://github.com/zips/neardup) | Removes near-duplicate documents from training data and RAG corpora with MinHash, checked exactly | C++ |
| [mdchunk](https://github.com/zips/mdchunk) | Splits Markdown into chunks for RAG without cutting code blocks or losing headings | TypeScript |
| [evalstats](https://github.com/zips/evalstats) | Confidence intervals, paired tests and eval sizing for LLM evals, with a CI gate for regressions | R |
| [evalmetrics](https://github.com/zips/evalmetrics) | Exact match, F1, ROUGE and BLEU for LLM answers in Java, matching the Python reference packages | Java |
| [ragmetrics](https://github.com/zips/ragmetrics) | Scores a RAG retriever: recall, precision, MRR and nDCG | Python |
| [ctxpack](https://github.com/zips/ctxpack) | Packs a folder of code into one prompt-ready file, skipping what .gitignore skips | Rust |
| [ctxtrim](https://github.com/zips/ctxtrim) | Fits a chat history into a token budget without splitting tool calls from their results | Python |
| [llmredact](https://github.com/zips/llmredact) | Swaps emails, phones and card numbers for placeholders before text reaches an LLM, then restores them | Python |
| [hiddentext](https://github.com/zips/hiddentext) | Finds and removes invisible characters used to smuggle instructions into prompts | Python |
| [llmstxt](https://github.com/zips/llmstxt) | Checks an llms.txt file, or drafts one from a sitemap | Go |

**SEO and marketing**

| Project | What it does | Language |
| --- | --- | --- |
| [sitecheck](https://github.com/zips/sitecheck) | Crawls a site and reports technical SEO problems | Python |
| [robotscheck](https://github.com/zips/robotscheck) | Tells you which crawlers a robots.txt blocks, and which line did it | Rust |
| [redirtrace](https://github.com/zips/redirtrace) | Follows redirect chains and flags loops, long chains and downgrades | Go |
| [utmkit](https://github.com/zips/utmkit) | Builds, checks and audits UTM campaign links | Python |
| [listclean](https://github.com/zips/listclean) | Cleans and de-duplicates contact lists before an import | Python |

**Ops and everyday**

| Project | What it does | Language |
| --- | --- | --- |
| [pulsewatch](https://github.com/zips/pulsewatch) | Uptime checks with alerts and a static status page | Python |
| [envcheck](https://github.com/zips/envcheck) | Compares .env with .env.example before a deploy breaks | Rust |
| [cronplain](https://github.com/zips/cronplain) | Explains a cron expression in plain English and shows the next runs | TypeScript |
| [invoicekit](https://github.com/zips/invoicekit) | Turns a JSON file into a PDF invoice | Python |

Every project has tests that run on each push, a release and an MIT licence.
