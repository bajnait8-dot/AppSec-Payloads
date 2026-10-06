# Local file inspection

`for3ntic.sh` reads a file with ExifTool and, when available, the optional `stegsnow` and legacy `stegno` commands. It appends their output and exit statuses to a report. It does not install packages or execute the input file.

```bash
bash Forensics/for3ntic.sh --check-deps
bash Forensics/for3ntic.sh --output inspection.txt -- '/path/to/file with spaces.jpg'
```

Run without a filename for the original interactive prompt. The default report name is **`Result.txt`**. Existing report content is preserved; new reports use restrictive permissions. The input must be a readable regular file. A report cannot be the input itself, a hard link to it, a symbolic link, or a non-regular file.

Install **ExifTool** separately using its [official instructions](https://exiftool.org/install.html). Missing optional commands are recorded as skipped. `stegno` is retained only for compatibility with existing installations; it is not assumed to be a package provided by your operating system. Tool availability does not mean that every format is supported by that tool.

Exit status `0` means all installed tools completed successfully; optional tools may have been skipped. Status `1` means a tool or report write failed. Status `2` means invalid arguments, input/report paths, or a missing required dependency. `--check-deps` returns `1` when ExifTool is unavailable and does not create a report.

A report is an observation, not a verdict that a file is harmless or contains hidden data. Real file parsers still process untrusted bytes; use an appropriate isolated analysis environment. Reports may contain sensitive metadata. This repository's tests use stub commands and synthetic files, not real forensic tools or payload samples.
