# System Design Blocks

Weekly system design posts: diagrams, trade-offs, and the reasoning behind each block.

System design is like LEGO. You have all the blocks in a box, but you choose what to use, where to use it, and when. Each post here looks at one block (or one idea that decides how blocks fit together) and why you would reach for it. The posts are also shared on LinkedIn every Saturday.

## Contents

| # | Post |
|---|------|
| 1 | [What Is System Design?](posts/01-what-is-system-design.md) |
| 2 | [What Are the Core Challenges of a Large System?](posts/02-core-challenges-of-a-large-system.md) |
| 3 | [How Should You Look at Systems?](posts/03-how-to-look-at-systems.md) |
| 4 | [What Are Sync and Async?](posts/04-sync-and-async.md) |
| 5 | [Why CAP?](posts/05-why-cap.md) |
| 6 | [Throughput and Latency](posts/06-throughput-and-latency.md) |

## Repository layout

```
README.md       contents, one line per post
posts/          one Markdown file per post, numbered in publishing order
images/         diagrams used in the posts
tools/          scripts that generate the diagrams
```

## Regenerating a diagram

The diagrams are drawn as SVG and rendered to PNG with `rsvg-convert` (part of librsvg).

```
python3 tools/make_cap_diagram.py
```

## License

Code and written content are released under the [MIT License](LICENSE). The diagrams in `images/` were created with Claude under my direction.
