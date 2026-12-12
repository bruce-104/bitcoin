Hi everyone,\
\
I was interested in exploring whether avoiding two full sorts per block would noticeably reduce the runtime of \`getblockstats\`.\
\
Take a block with 5,100 transactions, excluding the coinbase. By default, \`getblockstats\` sorts 5,100 fees and 5,100 transaction sizes. But to calculate \`medianfee\` and \`mediantxsize\`, it only needs the 2,550th and 2,551st values from each sorted list.\
\
In this example, \`std::nth_element\` puts the 2,551st value in place. The values to its left can be in \*any order\*, so the value immediately before it isn't necessarily the 2,550th smallest. That's why the change uses \`std::max_element\` to find the largest value in the lower half.\
\
The two middle values are averaged using the same integer division as before. For an odd number of values, \`std::nth_element\` gives the median directly. Empty inputs still return zero. I also changed the fee-rate sort so it no longer uses transaction weight to break ties. Each transaction still contributes its full weight. If a percentile falls within a group of transactions with the same fee rate, their order makes no difference to the result.\
\</br>\
\
\### Benchmarks\
The table shows how much time both changes together saved on the full default \`getblockstats\` call on regtest. Transaction counts exclude the coinbase.\
\</br>\
\
\<!--StartFragment-->\
Block | First run | Repeat\
\-- | -- | --\
1,556 transactions, replaying fees and sizes from block 413567 | 3.57% | 4.23%\
5,100 transactions, average across three varied blocks | 6.62% | 6.65%\
5,100 transactions, ordered by fee rate | 6.01% | 6.67%\
8,400 transactions, four distinct sizes | 5.89% | 6.50%\
\
\<!--EndFragment-->\
\
On the three varied blocks with 5,100 transactions each, the median saving was \*\*0.49 ms per call\*\* in the first run and \*\*0.48 ms\*\* in the repeat. There was no clear saving on the 64-transaction block. On the block with identical fees and sizes, the measured savings were 1.97% and 2.03%, although the control timings also varied.\
\
The saving on a single call is small. In a separate test querying ten consecutive regtest blocks, \*\*the median time saving across all ten calls was 5.68%\*\*.\
\
I also wanted to see how much time the two median calculations took on their own. Using the same three varied blocks, the estimated combined time for \`medianfee\` and \`mediantxsize\` fell from 98.08 µs to 30.03 µs, a reduction of about \*\*69.38%\*\*. The benchmark timed the two calculations separately.\
\</br>\
\
\### Testing\
\
\`test/functional/rpc_getblockstats.py\` passed on both [f313699]\(https\://github.com/bitcoin/bitcoin/commit/f3136990412781b6d7e95ee34d405712fe6559a8) and [926cd75]\(https\://github.com/bruce-104/bitcoin/commit/926cd7525db55f50b5977dfcf7c20a09f2fcee06) with seeds \`37190\` and \`9027\`. Both seeds use the same stored blocks.\
\
In a separate check, both implementations matched a fully sorted reference in all 491,456 cases. This included 171,269 cases where the average of the two middle values had to be rounded down. Both versions also matched an independent reference in 116,432 tests of the weighted fee-rate percentiles.\
\
\<details>\
\<summary>Benchmark setup and how to check the results\</summary>\
\
Codex ran the benchmarks on Debian 13 x86-64 with GCC 14.2, libstdc++ and \`-O2\`. One client sent sequential requests to two local regtest nodes with warm caches. It checked every timed response byte for byte.\
\
Each table entry is the median percentage reduction over 24 paired rounds. For the three varied blocks, the benchmark averaged the three timings for each build before comparing the builds in each round. The repeat used different CPU cores. The ten-block test used 48 paired rounds, with one request per height in each pass.\
\
The standalone median and percentile checks also passed under ASan and UBSan with leak detection disabled.\
\
The scripts, raw timings and test logs are in \`getblockstats-test-results.zip\`. To check the figures without running a node, run these commands from the extracted \`getblockstats\` directory.\
\
\`\`\`sh\
sha256sum -c SHA256SUMS\
cd results\
python3 ../verification.py\
\`\`\`\
\
The script checks the RPC results and prints the isolated timings from \`results/unit/fixture.csv\`.\
The README explains how to build both revisions and repeat the benchmarks.\
\
\</details>\
\
\</br>\
\
\*\*AI Disclosure\*\* - I used OpenAI Codex to implement the fee-rate comparison, write & run the benchmark tests, collate the results & write the Benchmark setup instructions.\
\
\
Thanks,\
Bruce\
\</br>\
\
Download the test results and files to reproduce;\
[getblockstats-test-results.zip]\(https\://github.com/user-attachments/files/36267089/getblockstats.zip)