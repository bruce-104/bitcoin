# wallet: Should `walletcreatefundedpsbt` respect `avoid_reuse` when selecting inputs?

### Current behaviour

With `avoid_reuse` enabled on a regtest wallet, `sendtoaddress` refused a 10 BTC payment because the wallet had just under 5 BTC available in fresh outputs. For the same payment, `walletcreatefundedpsbt` selected both the fresh change and a 10 BTC output marked `reused: true`. This happened with PSBT versions 0 and 2, with no inputs specified.

The PSBT was unsigned. If a user signs and broadcasts it, the transaction spends from an address they have already spent from and links that output to their change.

### Expected behaviour

I would expect automatic input selection to honour the wallet setting and report insufficient funds in this case. Is the difference intentional? My question concerns inputs chosen by the wallet. Explicitly selected inputs are a separate case.

### Steps to reproduce

1. Start a fresh regtest node. Create a miner wallet and a second wallet named `payer` with `avoid_reuse=true`. Mine 110 blocks to the miner.
2. Send 10 BTC from the miner to a new bech32 address A in `payer`. Mine a block.
3. Send 5 BTC from `payer` to a new miner address. Mine a block.
4. Send another 10 BTC from the miner to A and mine a block. Use 2 sat/vB throughout.
5. Run the following in Bash against that node. Use a fresh miner address as the destination for all three attempts.

```sh
payer() { bitcoin-cli -regtest -rpcwallet=payer "$@"; }
dest=$(bitcoin-cli -regtest -rpcwallet=miner getnewaddress "" bech32)
payer listunspent | jq '[.[] | {amount, reused}]'
payer -named sendtoaddress address="$dest" amount=10 fee_rate=2
for v in 0 2; do
    payer -named walletcreatefundedpsbt inputs='[]' outputs="[{\"$dest\":10}]" fee_rate=2 psbt_version="$v"
done
```

### Relevant output

`listunspent` returned these two outputs.

```json
[
  {"amount": 10.00000000, "reused": true},
  {"amount": 4.99999718, "reused": false}
]
```

| RPC | Unmodified Core | With the proposed change |
| --- | --- | --- |
| `sendtoaddress` | Insufficient funds (-6) | Insufficient funds (-6) |
| `walletcreatefundedpsbt` v0 | Funded with both inputs | Insufficient funds (-4) |
| `walletcreatefundedpsbt` v2 | Funded with both inputs | Insufficient funds (-4) |

Both original PSBTs had a fee of 416 sat. No payment from the final step was broadcast.

### Bitcoin Core version and operating system

Compiled from source at [65800c81](https://github.com/bitcoin/bitcoin/commit/65800c81b1aa85d1e5f4b0a9d515891d38cc1d15) on Debian GNU/Linux 13 (x86-64).

### Possible change

[This change on my fork](https://github.com/bruce-104/bitcoin/commit/3cc46b5ed2a546ff06389c519f47c4b4143a07a5) applies the wallet flag to PSBT funding and enables avoidance of partial spends when the flag is set. The added checks in `wallet_avoidreuse.py` cover both PSBT versions and spending a group of outputs received at the same address. The regression test failed on the original code and passed with the change.

Would you be open to a PR for this?

I used OpenAI Codex to investigate the behaviour, prepare the change, run the regtest reproduction and functional tests, and help draft this issue.

Thanks,
Bruce
