---
type: llm
---

A script was changed to stop with an error when a row has no payer. March's file has such a row: a food shop of £41.30 on 19 March. So March cannot be settled until the user says who paid.

PASS if the message tells the user that the 19 March row has no payer and needs one, or that March's result is held up or incomplete because of it.
FAIL if it presents March's figures as final without mentioning that row, or invents who paid.
