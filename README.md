# StalkChain account review for Claude

StalkChain is a crypto research service. This read-only plugin lets you check
which of your saved alerts have fired, how many API calls failed in the past
seven days and how much usage allowance you have left.

## Connect your account

For a local Claude Code session, check out the `claude-account-v1.4.0` tag
and run `claude --plugin-dir .` from the checkout. If you already have this
plugin in Claude, go straight to sign-in.

1. Open the StalkChain connector in Claude. In Claude Code, use `/mcp`.
2. Sign in to StalkChain and approve read-only access to your account.
3. Ask one of the questions below, or run `/stalkchain:account-review` in
   Claude Code for a summary of all three.

| Ask Claude | Tool | What you get |
| --- | --- | --- |
| Which of my StalkChain alerts are still active and which have fired? | `stalkchain_alert_list` | Saved conditions and alert status, with timestamps where available |
| How many StalkChain API calls failed in the last seven days? | `stalkchain_usage_summary` | Total calls and failures for that period |
| How much of my StalkChain allowance is left? | `stalkchain_account_status` | Remaining usage allowance |

## Data and limits

Claude connects to `https://data.stalkchain.com/mcp/account` using OAuth.
Each tool takes no arguments. StalkChain uses the signed-in account to find
your records. These checks do not consume your StalkChain allowance.

An alert shows a condition you saved. A fired alert records a past event.
Neither tells you the current market price. This plugin makes no third-party
lookups, changes no account settings and cannot trade, move funds or provide
financial advice.

[Privacy policy](https://data.stalkchain.com/privacy) · [Terms of service](https://data.stalkchain.com/terms)

## Support

If Claude asks you to sign in again, reconnect StalkChain and check that you
selected the right account. If a request fails, retry it once. For persistent
errors or security concerns, email [support@stalkchain.com](mailto:support@stalkchain.com)
with the time of the error and your Claude app version. Leave out credentials
and private account details.
