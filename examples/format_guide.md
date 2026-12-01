# Input file format

Use a plain UTF-8 text file. Both the benchmark CLI and the Python lab CLI accept files with or without a UTF-8 byte-order mark. The bundled Windows lab executable accepts both forms as well.

1. The first nonblank line contains a positive integer giving the number of instances.
2. Each following nonblank line contains one instance as a whitespace-separated list of non-negative decimal integers. The number of instance lines must match the header.

Each occurrence is a separate item, so duplicate values and zeros are allowed. Specify the number of groups with the command-line option `-k`.

```text
3
4 5 6 7 8 4 3 2 8 9 12 11
10 20 30 40 50
0 1 1 1 1 1 1 1 1 1
```

See the [command-line reference](../docs/cli.md) and [lab output format](../lab/README.md#input-and-output).
