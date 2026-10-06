# General input robustness

## Big List of Naughty Strings

| File | Intended use | Format |
| --- | --- | --- |
| [blns.json](blns.json) | Machine-readable regression-test inputs | JSON array containing 511 distinct strings |
| [big-list-of-naughty-strings.txt](big-list-of-naughty-strings.txt) | Existing annotated examples for manual reading | Historical text snapshot; comments and repetition remain intact |

The new JSON dataset comes from [Max Woolf's Big List of Naughty Strings](https://github.com/minimaxir/big-list-of-naughty-strings/tree/db33ec7b1d5d9616a88c76394b7d0897bd0b97eb). It preserves the decoded value and first-occurrence order of each upstream string, removing four exact repeated values. Non-ASCII characters are serialized as JSON escapes for reviewability; loading JSON restores the original characters. Do not strip whitespace or normalize Unicode before testing.

The upstream revision, hashes, and transformation are recorded in the [source registry](../../maintenance/upstreams.json), with the [MIT notice](../../docs/licenses/big-list-of-naughty-strings-MIT.txt). The older text file is not claimed to match this JSON version and has not been overwritten.

Load the JSON with a standard parser. Physical JSON lines are not test cases. For each value, assert the outcome defined by your field's contract: valid data is preserved correctly, rejected data produces a controlled validation response, and unexpected input does not produce an unhandled server error. A string rejected by one field may be valid in another.

These are regression-test inputs, not a complete security assessment or a vulnerability detector. Existing alternative lists in this directory retain their original formats and attribution.
