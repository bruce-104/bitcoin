Updated RPCs
------------

- `listreceivedbyaddress` now returns an `outpoints` array for each address.
  Each entry gives the `txid` and `vout` of an output included in the amount
  received, even if that output has since been spent. The `txids` array now
  lists each transaction only once, even if it paid several outputs to the same
  address. Callers that need one entry per received output should use
  `outpoints` instead. (#37209)
