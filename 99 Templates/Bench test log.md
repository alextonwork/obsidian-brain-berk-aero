---
tags: [mine, bench-test]
created: <% tp.date.now("YYYY-MM-DD HH:mm") %>
board: <% await tp.system.suggester(["Board 1", "Board 2", "Board 3", "Carrier v3", "LC1"], ["[[Board 1]]", "[[Board 2 perception board]]", "[[Board 3 gimbal board]]", "[[Carrier v3]]", "[[LC1]]"]) %>
result: <% await tp.system.suggester(["PASS", "FAIL", "PARTIAL"], ["PASS", "FAIL", "PARTIAL"]) %>
---
# <% tp.file.title %>

**What I tested:** <% tp.file.cursor() %>
**Requirement / check:** (paste the VER or REQ note link)
**Setup:** supply, load, instruments ([[FNIRSI 2C53T scope]]?)

## Expected
## Measured
| Point | Expected | Measured | OK? |
|---|---|---|---|
|  |  |  |  |

## Photos / scope shots
## Notes
