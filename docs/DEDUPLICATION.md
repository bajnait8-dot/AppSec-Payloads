# Deduplication record

This cleanup removes **15,957 repeated entries from 81 flat files**, saving 280,446 bytes. The manifest covers 86 reviewed lists; comment-only repetition can remain.

First-occurrence order, distinct entry bytes, and annotation/blank records were checked before applying the changes. Category paths and executable reference files were retained.

This is a record of this cleanup, not a claim that the whole collection is duplicate-free. The audit does not inspect members inside archives or collapse near-matches.

## Flat files cleaned

| File | Repeated entries removed |
| --- | ---: |
| [Auxiliary Data and Tools/common-surnames.txt](../Auxiliary%20Data%20and%20Tools/common-surnames.txt) | 4000 |
| [Auxiliary Data and Tools/http-request-headers/http-request-headers-common-non-standard-examples.txt](../Auxiliary%20Data%20and%20Tools/http-request-headers/http-request-headers-common-non-standard-examples.txt) | 1 |
| [Auxiliary Data and Tools/http-request-headers/http-request-headers-common-non-standard-fields.txt](../Auxiliary%20Data%20and%20Tools/http-request-headers/http-request-headers-common-non-standard-fields.txt) | 1 |
| [Auxiliary Data and Tools/street-names.txt](../Auxiliary%20Data%20and%20Tools/street-names.txt) | 17 |
| [Command Injection/Unix.txt](../Command%20Injection/Unix.txt) | 4 |
| [Command Injection/commands.txt](../Command%20Injection/commands.txt) | 28 |
| [Cross Site Scripting/quick.txt](../Cross%20Site%20Scripting/quick.txt) | 5 |
| [Default & Common Credentials/Common-Credentials/100k-most-used-passwords-NCSC.txt](../Default%20%26%20Common%20Credentials/Common-Credentials/100k-most-used-passwords-NCSC.txt) | 57 |
| [Default & Common Credentials/Default-Credentials/ftp-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/ftp-betterdefaultpasslist.txt) | 2 |
| [Default & Common Credentials/Default-Credentials/mssql-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/mssql-betterdefaultpasslist.txt) | 1 |
| [Default & Common Credentials/Default-Credentials/oracle-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/oracle-betterdefaultpasslist.txt) | 44 |
| [Default & Common Credentials/Default-Credentials/ssh-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/ssh-betterdefaultpasslist.txt) | 1 |
| [Default & Common Credentials/Default-Credentials/telnet-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/telnet-betterdefaultpasslist.txt) | 4 |
| [Default & Common Credentials/Default-Credentials/telnet-phenoelit.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/telnet-phenoelit.txt) | 10 |
| [Default & Common Credentials/Default-Credentials/tomcat-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/tomcat-betterdefaultpasslist.txt) | 3 |
| [Default & Common Credentials/Default-Credentials/windows-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/windows-betterdefaultpasslist.txt) | 1 |
| [Discovery/Dork/Git/wordlist.txt](../Discovery/Dork/Git/wordlist.txt) | 2 |
| [Discovery/Dork/Google/wordlist.txt](../Discovery/Dork/Google/wordlist.txt) | 118 |
| [Discovery/Dork/Shodan/Recon.txt](../Discovery/Dork/Shodan/Recon.txt) | 1 |
| [Discovery/Infrastructure/TCP_ports.txt](../Discovery/Infrastructure/TCP_ports.txt) | 3 |
| [Discovery/Infrastructure/common-router-ips.txt](../Discovery/Infrastructure/common-router-ips.txt) | 1 |
| [Discovery/Variables/secret-keywords.txt](../Discovery/Variables/secret-keywords.txt) | 1 |
| [Discovery/Web-Content/AdobeCQ-AEM.txt](../Discovery/Web-Content/AdobeCQ-AEM.txt) | 5 |
| [Discovery/Web-Content/Apache.fuzz.txt](../Discovery/Web-Content/Apache.fuzz.txt) | 1 |
| [Discovery/Web-Content/CMS/Sharepoint.fuzz.txt](../Discovery/Web-Content/CMS/Sharepoint.fuzz.txt) | 3 |
| [Discovery/Web-Content/CMS/joomla-plugins.fuzz.txt](../Discovery/Web-Content/CMS/joomla-plugins.fuzz.txt) | 3 |
| [Discovery/Web-Content/CMS/sharepoint.txt](../Discovery/Web-Content/CMS/sharepoint.txt) | 3 |
| [Discovery/Web-Content/Domino-Hunter/Domino-Files.txt](../Discovery/Web-Content/Domino-Hunter/Domino-Files.txt) | 1 |
| [Discovery/Web-Content/LinuxFileList.txt](../Discovery/Web-Content/LinuxFileList.txt) | 2 |
| [Discovery/Web-Content/Oracle EBS wordlist.txt](../Discovery/Web-Content/Oracle%20EBS%20wordlist.txt) | 2 |
| [Discovery/Web-Content/api/objects.txt](../Discovery/Web-Content/api/objects.txt) | 3 |
| [Discovery/Web-Content/directory-list-1.0.txt](../Discovery/Web-Content/directory-list-1.0.txt) | 22 |
| [Discovery/Web-Content/directory-list-2.3-big.txt](../Discovery/Web-Content/directory-list-2.3-big.txt) | 33 |
| [Discovery/Web-Content/frontpage.txt](../Discovery/Web-Content/frontpage.txt) | 1 |
| [Discovery/Web-Content/golang.txt](../Discovery/Web-Content/golang.txt) | 68 |
| [Discovery/Web-Content/raft-large-directories-lowercase.txt](../Discovery/Web-Content/raft-large-directories-lowercase.txt) | 4 |
| [Discovery/Web-Content/raft-large-directories.txt](../Discovery/Web-Content/raft-large-directories.txt) | 4 |
| [Discovery/Web-Content/raft-large-extensions-lowercase.txt](../Discovery/Web-Content/raft-large-extensions-lowercase.txt) | 1 |
| [Discovery/Web-Content/raft-large-extensions.txt](../Discovery/Web-Content/raft-large-extensions.txt) | 1 |
| [Discovery/Web-Content/raft-large-files-lowercase.txt](../Discovery/Web-Content/raft-large-files-lowercase.txt) | 2 |
| [Discovery/Web-Content/raft-large-files.txt](../Discovery/Web-Content/raft-large-files.txt) | 4 |
| [Discovery/Web-Content/weblogic.txt](../Discovery/Web-Content/weblogic.txt) | 1 |
| [Discovery/Web-Content/wp-files.txt](../Discovery/Web-Content/wp-files.txt) | 4 |
| [File Inclusion/LFI-WindowsFileCheck.txt](../File%20Inclusion/LFI-WindowsFileCheck.txt) | 1 |
| [File Inclusion/Linux-files.txt](../File%20Inclusion/Linux-files.txt) | 3 |
| [File Inclusion/List_Of_File_To_Include.txt](../File%20Inclusion/List_Of_File_To_Include.txt) | 201 |
| [File Inclusion/List_Of_File_To_Include_NullByteAdded.txt](../File%20Inclusion/List_Of_File_To_Include_NullByteAdded.txt) | 106 |
| [File Inclusion/Traversal.txt](../File%20Inclusion/Traversal.txt) | 2019 |
| [File Inclusion/dot-slash-PathTraversal_and_LFI_pairing.txt](../File%20Inclusion/dot-slash-PathTraversal_and_LFI_pairing.txt) | 227 |
| [File Upload/extensions.txt](../File%20Upload/extensions.txt) | 2 |
| [Fuzzing/Databases/Postgres-Enumeration.fuzzdb.txt](../Fuzzing/Databases/Postgres-Enumeration.fuzzdb.txt) | 1 |
| [Fuzzing/Encoding-Characters/numeric-fields-only.txt](../Fuzzing/Encoding-Characters/numeric-fields-only.txt) | 4 |
| [Fuzzing/Encoding-Characters/special-chars.txt](../Fuzzing/Encoding-Characters/special-chars.txt) | 1 |
| [Fuzzing/Injection-Payloads/FormatString-Jhaddix.txt](../Fuzzing/Injection-Payloads/FormatString-Jhaddix.txt) | 16 |
| [Fuzzing/Injection-Payloads/SSI-Injection-Jhaddix.txt](../Fuzzing/Injection-Payloads/SSI-Injection-Jhaddix.txt) | 1 |
| [Fuzzing/OS-Specific-Attacks/Windows-Attacks.fuzzdb.txt](../Fuzzing/OS-Specific-Attacks/Windows-Attacks.fuzzdb.txt) | 39 |
| [Fuzzing/Passwords/000webhost.txt](../Fuzzing/Passwords/000webhost.txt) | 2 |
| [Fuzzing/Passwords/Ashley-Madison.txt](../Fuzzing/Passwords/Ashley-Madison.txt) | 29 |
| [Fuzzing/Passwords/Honeypot-Captures/python-heralding-sep2019.txt](../Fuzzing/Passwords/Honeypot-Captures/python-heralding-sep2019.txt) | 1 |
| [Fuzzing/Passwords/Lizard-Squad.txt](../Fuzzing/Passwords/Lizard-Squad.txt) | 1 |
| [Fuzzing/Passwords/SCRABBLE/Merriam-Webster-SCRABBLE-4thEdition.txt](../Fuzzing/Passwords/SCRABBLE/Merriam-Webster-SCRABBLE-4thEdition.txt) | 569 |
| [Fuzzing/Passwords/SCRABBLE/SCRABBLE-munged-large.txt](../Fuzzing/Passwords/SCRABBLE/SCRABBLE-munged-large.txt) | 7397 |
| [Fuzzing/Passwords/bt4-password.txt](../Fuzzing/Passwords/bt4-password.txt) | 26 |
| [Fuzzing/Passwords/clarkson-university-82.txt](../Fuzzing/Passwords/clarkson-university-82.txt) | 12 |
| [Fuzzing/Passwords/darkc0de.txt](../Fuzzing/Passwords/darkc0de.txt) | 476 |
| [Fuzzing/Passwords/hotmail.txt](../Fuzzing/Passwords/hotmail.txt) | 4 |
| [Fuzzing/Passwords/richelieu-french-top20000.txt](../Fuzzing/Passwords/richelieu-french-top20000.txt) | 5 |
| [Fuzzing/Passwords/unkown-azul.txt](../Fuzzing/Passwords/unkown-azul.txt) | 282 |
| [LDAP Injection/fuzz.txt](../LDAP%20Injection/fuzz.txt) | 14 |
| [Open Redirect/payload.txt](../Open%20Redirect/payload.txt) | 6 |
| [Remote Code Execution/curl.txt](../Remote%20Code%20Execution/curl.txt) | 5 |
| [Remote Code Execution/ping.txt](../Remote%20Code%20Execution/ping.txt) | 5 |
| [SQL Injection/hybrid.txt](../SQL%20Injection/hybrid.txt) | 6 |
| [SQL Injection/union-select.txt](../SQL%20Injection/union-select.txt) | 3 |
| [Source Code Analysis/malicious.txt](../Source%20Code%20Analysis/malicious.txt) | 2 |
| [Source Code Analysis/repo-scan.txt](../Source%20Code%20Analysis/repo-scan.txt) | 6 |
| [Subdomain Takeover/fingerprints.txt](../Subdomain%20Takeover/fingerprints.txt) | 1 |
| [Template Injection/Server Side Templete Injection/master.txt](../Template%20Injection/Server%20Side%20Templete%20Injection/master.txt) | 1 |
| [User-Agents/UserAgents-IE.txt](../User-Agents/UserAgents-IE.txt) | 8 |
| [Usernames/Names/names.txt](../Usernames/Names/names.txt) | 1 |
| [Usernames/cirt-default-usernames.txt](../Usernames/cirt-default-usernames.txt) | 1 |

## Identical files retained

The existing tree contains 25 byte-identical file groups (61 additional copies). Their paths remain intact for the reasons below. Machine-readable hashes and paths are in [file-duplicates.json](../maintenance/file-duplicates.json).

### Group 1

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/CmdServlet.java](../Web-Shells/FuzzDB/jsp/CmdServlet.java)
- [Web-Shells/FuzzDB/servlet/CmdServlet.java](../Web-Shells/FuzzDB/servlet/CmdServlet.java)
- [Web-Shells/JSP/hackk8/jsp2/CmdServlet.java](../Web-Shells/JSP/hackk8/jsp2/CmdServlet.java)
- [Web-Shells/JSP/hackk8/jsp_77/CmdServlet.java](../Web-Shells/JSP/hackk8/jsp_77/CmdServlet.java)

### Group 2

Filename and extension variants are intentional upload/parser test cases; identical content does not make their names interchangeable.

- [Remote Code Execution/PHPInfo/phpinfo.""gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.%22%22gif)
- [Remote Code Execution/PHPInfo/phpinfo."gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.%22gif)
- [Remote Code Execution/PHPInfo/phpinfo.''gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.%27%27gif)
- [Remote Code Execution/PHPInfo/phpinfo.'gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.%27gif)
- [Remote Code Execution/PHPInfo/phpinfo.php-1.gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.php-1.gif)
- [Remote Code Execution/PHPInfo/phpinfo.php.""gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.php.%22%22gif)
- [Remote Code Execution/PHPInfo/phpinfo.php."gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.php.%22gif)
- [Remote Code Execution/PHPInfo/phpinfo.php.''gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.php.%27%27gif)
- [Remote Code Execution/PHPInfo/phpinfo.php.'gif](../Remote%20Code%20Execution/PHPInfo/phpinfo.php.%27gif)

### Group 3

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/list.php](../Web-Shells/FuzzDB/list.php)
- [Web-Shells/FuzzDB/php/list.php](../Web-Shells/FuzzDB/php/list.php)

### Group 4

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/ListServlet.class](../Web-Shells/FuzzDB/jsp/ListServlet.class)
- [Web-Shells/JSP/hackk8/jsp2/ListServlet.class](../Web-Shells/JSP/hackk8/jsp2/ListServlet.class)
- [Web-Shells/JSP/hackk8/jsp_77/ListServlet.class](../Web-Shells/JSP/hackk8/jsp_77/ListServlet.class)

### Group 5

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/net-friend/asp/asp目录可写扫描/01.aspx](../Web-Shells/net-friend/asp/asp%E7%9B%AE%E5%BD%95%E5%8F%AF%E5%86%99%E6%89%AB%E6%8F%8F/01.aspx)
- [Web-Shells/net-friend/asp/asp目录可写扫描/1.aspx](../Web-Shells/net-friend/asp/asp%E7%9B%AE%E5%BD%95%E5%8F%AF%E5%86%99%E6%89%AB%E6%8F%8F/1.aspx)
- [Web-Shells/net-friend/asp/asp目录可写扫描/finaly.aspx](../Web-Shells/net-friend/asp/asp%E7%9B%AE%E5%BD%95%E5%8F%AF%E5%86%99%E6%89%AB%E6%8F%8F/finaly.aspx)
- [Web-Shells/net-friend/可读写目录探测/从注册表中读存在路径.aspx](../Web-Shells/net-friend/%E5%8F%AF%E8%AF%BB%E5%86%99%E7%9B%AE%E5%BD%95%E6%8E%A2%E6%B5%8B/%E4%BB%8E%E6%B3%A8%E5%86%8C%E8%A1%A8%E4%B8%AD%E8%AF%BB%E5%AD%98%E5%9C%A8%E8%B7%AF%E5%BE%84.aspx)

### Group 6

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/cmd.php](../Web-Shells/FuzzDB/cmd.php)
- [Web-Shells/FuzzDB/php/cmd.php](../Web-Shells/FuzzDB/php/cmd.php)

### Group 7

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/CmdServlet.class](../Web-Shells/FuzzDB/jsp/CmdServlet.class)
- [Web-Shells/JSP/hackk8/jsp2/CmdServlet.class](../Web-Shells/JSP/hackk8/jsp2/CmdServlet.class)
- [Web-Shells/JSP/hackk8/jsp_77/CmdServlet.class](../Web-Shells/JSP/hackk8/jsp_77/CmdServlet.class)

### Group 8

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/ListServlet.java](../Web-Shells/FuzzDB/jsp/ListServlet.java)
- [Web-Shells/FuzzDB/servlet/ListServlet.java](../Web-Shells/FuzzDB/servlet/ListServlet.java)
- [Web-Shells/JSP/hackk8/jsp2/ListServlet.java](../Web-Shells/JSP/hackk8/jsp2/ListServlet.java)
- [Web-Shells/JSP/hackk8/jsp_77/ListServlet.java](../Web-Shells/JSP/hackk8/jsp_77/ListServlet.java)

### Group 9

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/UpServlet.class](../Web-Shells/FuzzDB/jsp/UpServlet.class)
- [Web-Shells/JSP/hackk8/jsp2/UpServlet.class](../Web-Shells/JSP/hackk8/jsp2/UpServlet.class)
- [Web-Shells/JSP/hackk8/jsp_77/UpServlet.class](../Web-Shells/JSP/hackk8/jsp_77/UpServlet.class)

### Group 10

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/list.jsp](../Web-Shells/FuzzDB/jsp/list.jsp)
- [Web-Shells/FuzzDB/list.jsp](../Web-Shells/FuzzDB/list.jsp)
- [Web-Shells/JSP/hackk8/jsp2/list.jsp](../Web-Shells/JSP/hackk8/jsp2/list.jsp)
- [Web-Shells/JSP/hackk8/jsp_77/list.jsp](../Web-Shells/JSP/hackk8/jsp_77/list.jsp)

### Group 11

The same zero-padded five-digit data is indexed as auxiliary values and numeric PIN test data. Preserve both category paths; the filename alone does not establish that every number is an assigned postal code.

- [Auxiliary Data and Tools/zip-codes.txt](../Auxiliary%20Data%20and%20Tools/zip-codes.txt)
- [Fuzzing/1-2-3-4-5-6 Digit Pins/5digit.txt](../Fuzzing/1-2-3-4-5-6%20Digit%20Pins/5digit.txt)

### Group 12

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/sh/up.sh](../Web-Shells/FuzzDB/sh/up.sh)
- [Web-Shells/FuzzDB/up.sh](../Web-Shells/FuzzDB/up.sh)

### Group 13

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/jsp/UpServlet.java](../Web-Shells/FuzzDB/jsp/UpServlet.java)
- [Web-Shells/FuzzDB/servlet/UpServlet.java](../Web-Shells/FuzzDB/servlet/UpServlet.java)
- [Web-Shells/JSP/hackk8/jsp2/UpServlet.java](../Web-Shells/JSP/hackk8/jsp2/UpServlet.java)
- [Web-Shells/JSP/hackk8/jsp_77/UpServlet.java](../Web-Shells/JSP/hackk8/jsp_77/UpServlet.java)

### Group 14

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/JSP/hackk8/fuck-jsp/no.jsp](../Web-Shells/JSP/hackk8/fuck-jsp/no.jsp)
- [Web-Shells/JSP/jfolder01.jsp](../Web-Shells/JSP/jfolder01.jsp)
- [Web-Shells/JSP/no.jsp](../Web-Shells/JSP/no.jsp)
- [Web-Shells/net-friend/jsp/no.jsp](../Web-Shells/net-friend/jsp/no.jsp)

### Group 15

Filename and extension variants are intentional upload/parser test cases; identical content does not make their names interchangeable.

- [Remote Code Execution/PHPInfo/phpinfo.jpg.php](../Remote%20Code%20Execution/PHPInfo/phpinfo.jpg.php)
- [Remote Code Execution/PHPInfo/phpinfo.php](../Remote%20Code%20Execution/PHPInfo/phpinfo.php)
- [Remote Code Execution/PHPInfo/phpinfo.php3](../Remote%20Code%20Execution/PHPInfo/phpinfo.php3)
- [Remote Code Execution/PHPInfo/phpinfo.php4](../Remote%20Code%20Execution/PHPInfo/phpinfo.php4)
- [Remote Code Execution/PHPInfo/phpinfo.php5](../Remote%20Code%20Execution/PHPInfo/phpinfo.php5)
- [Remote Code Execution/PHPInfo/phpinfo.php7](../Remote%20Code%20Execution/PHPInfo/phpinfo.php7)
- [Remote Code Execution/PHPInfo/phpinfo.php;.txt](../Remote%20Code%20Execution/PHPInfo/phpinfo.php%3B.txt)
- [Remote Code Execution/PHPInfo/phpinfo.phpt](../Remote%20Code%20Execution/PHPInfo/phpinfo.phpt)
- [Remote Code Execution/PHPInfo/phpinfo.pht](../Remote%20Code%20Execution/PHPInfo/phpinfo.pht)
- [Remote Code Execution/PHPInfo/phpinfo.phtml](../Remote%20Code%20Execution/PHPInfo/phpinfo.phtml)
- [Remote Code Execution/PHPInfo/phpinfo.txt](../Remote%20Code%20Execution/PHPInfo/phpinfo.txt)

### Group 16

Header names are available in both web-content discovery and cache-testing contexts. Both raw-file paths are retained.

- [Discovery/Web-Content/BurpSuite-ParamMiner/lowercase-headers](../Discovery/Web-Content/BurpSuite-ParamMiner/lowercase-headers)
- [Web Cache Deception/param_miner.txt](../Web%20Cache%20Deception/param_miner.txt)

### Group 17

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/cmd.sh](../Web-Shells/FuzzDB/cmd.sh)
- [Web-Shells/FuzzDB/sh/cmd.sh](../Web-Shells/FuzzDB/sh/cmd.sh)

### Group 18

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/138shell/S/smtpd.py.txt](../Web-Shells/138shell/S/smtpd.py.txt)
- [Web-Shells/py/smtpd.py](../Web-Shells/py/smtpd.py)

### Group 19

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/JSP/JFolder.jsp](../Web-Shells/JSP/JFolder.jsp)
- [Web-Shells/JSP/hackk8/fuck-jsp/JFolder.jsp](../Web-Shells/JSP/hackk8/fuck-jsp/JFolder.jsp)
- [Web-Shells/net-friend/jsp/JFolder.jsp](../Web-Shells/net-friend/jsp/JFolder.jsp)

### Group 20

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/net-friend/aspx/aspxspy/read.txt](../Web-Shells/net-friend/aspx/aspxspy/read.txt)
- [Web-Shells/net-friend/aspx/read.txt](../Web-Shells/net-friend/aspx/read.txt)

### Group 21

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/JSP/hackk8/JSP/JSP无组件实现WEB上传.rar](../Web-Shells/JSP/hackk8/JSP/JSP%E6%97%A0%E7%BB%84%E4%BB%B6%E5%AE%9E%E7%8E%B0WEB%E4%B8%8A%E4%BC%A0.rar)
- [Web-Shells/JSP/hackk8/JSP_66/JSP无组件实现WEB上传.rar](../Web-Shells/JSP/hackk8/JSP_66/JSP%E6%97%A0%E7%BB%84%E4%BB%B6%E5%AE%9E%E7%8E%B0WEB%E4%B8%8A%E4%BC%A0.rar)

### Group 22

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/asp/RemExp.asp](../Web-Shells/asp/RemExp.asp)
- [Web-Shells/asp/Server Variables.asp](../Web-Shells/asp/Server%20Variables.asp)
- [Web-Shells/asp/cpanel.asp](../Web-Shells/asp/cpanel.asp)
- [Web-Shells/asp/klasvayv.asp](../Web-Shells/asp/klasvayv.asp)
- [Web-Shells/asp/xx.asp](../Web-Shells/asp/xx.asp)

### Group 23

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/list.sh](../Web-Shells/FuzzDB/list.sh)
- [Web-Shells/FuzzDB/sh/list.sh](../Web-Shells/FuzzDB/sh/list.sh)

### Group 24

Imported reference collections retain their package layouts and original paths. No collection-wide flattening or replacement with symlinks is performed; raw GitHub downloads and relative references would otherwise change.

- [Web-Shells/FuzzDB/php/up.php](../Web-Shells/FuzzDB/php/up.php)
- [Web-Shells/FuzzDB/up.php](../Web-Shells/FuzzDB/up.php)

### Group 25

These files already had local modifications at the start of the cleanup. They were excluded from edits.

- [Web-Shells/net-friend/aspx/aspxspy.aspx](../Web-Shells/net-friend/aspx/aspxspy.aspx)
- [Web-Shells/net-friend/aspx/aspxspy/1.aspx](../Web-Shells/net-friend/aspx/aspxspy/1.aspx)
- [Web-Shells/net-friend/aspx/aspxspy/aspxspy.aspx](../Web-Shells/net-friend/aspx/aspxspy/aspxspy.aspx)

## Structured and correlated data retained

The following files contain repeated lines that require record-level review rather than flat line deletion. Their complete byte contents were preserved.

| File | Reason |
| --- | --- |
| [API Security Testing/bola-idor.txt](../API%20Security%20Testing/bola-idor.txt) | Multi-line request/header examples. |
| [Auxiliary Data and Tools/cities.txt](../Auxiliary%20Data%20and%20Tools/cities.txt) | Row correspondence with city-state-country.txt. |
| [Auxiliary Data and Tools/city-state-country.txt](../Auxiliary%20Data%20and%20Tools/city-state-country.txt) | Row correspondence with cities.txt. |
| [Cross Site Request Forgery/modern.txt](../Cross%20Site%20Request%20Forgery/modern.txt) | Multi-line HTML/JavaScript examples. |
| [Cross Site Scripting/XSS1.txt](../Cross%20Site%20Scripting/XSS1.txt) | Includes multi-line HTML examples; repeated markup can be required. |
| [Cross Site Scripting/html_tag_6000+.txt](../Cross%20Site%20Scripting/html_tag_6000%2B.txt) | Includes multi-line HTML examples; repeated markup can be required. |
| [Cross Site Scripting/master.txt](../Cross%20Site%20Scripting/master.txt) | Includes multi-line HTML examples; repeated markup can be required. |
| [Cross Site Scripting/payload.txt](../Cross%20Site%20Scripting/payload.txt) | Includes multi-line HTML examples; repeated markup can be required. |
| [Default & Common Credentials/Default-Credentials/oracle-ebs-passwordlist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/oracle-ebs-passwordlist.txt) | Paired rows with oracle-ebs-userlist.txt. |
| [Default & Common Credentials/Default-Credentials/oracle-ebs-userlist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/oracle-ebs-userlist.txt) | Paired rows with oracle-ebs-passwordlist.txt. |
| [Discovery/Web-Content/Domino-Hunter/LICENCE](../Discovery/Web-Content/Domino-Hunter/LICENCE) | Upstream licence text. |
| [Fuzzing/General-Fuzzing/big-list-of-naughty-strings.txt](../Fuzzing/General-Fuzzing/big-list-of-naughty-strings.txt) | Sectioned reference corpus with repeated examples and invisible characters. |
| [Fuzzing/Passwords/honeynet-withcount.txt](../Fuzzing/Passwords/honeynet-withcount.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Passwords/honeynet.txt](../Fuzzing/Passwords/honeynet.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Passwords/honeynet2.txt](../Fuzzing/Passwords/honeynet2.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Passwords/phpbb-cleaned-up.txt](../Fuzzing/Passwords/phpbb-cleaned-up.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Passwords/phpbb-withcount.txt](../Fuzzing/Passwords/phpbb-withcount.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Passwords/phpbb.txt](../Fuzzing/Passwords/phpbb.txt) | Related counted/uncounted corpus; preserve row correspondence and provenance. |
| [Fuzzing/Protocol-Format-Fuzzing/XML-FUZZ.txt](../Fuzzing/Protocol-Format-Fuzzing/XML-FUZZ.txt) | Multi-line XML structures. |
| [HTTP Request Smuggling/payload.txt](../HTTP%20Request%20Smuggling/payload.txt) | Multi-line HTTP request fixtures. |
| [Host Header Injection/payload.txt](../Host%20Header%20Injection/payload.txt) | Header sequences where duplicates are part of the example. |
| [Insecure Deserialization/python.txt](../Insecure%20Deserialization/python.txt) | Multi-line serialized data and source examples. |
| [LDAP Injection/Login.txt](../LDAP%20Injection/Login.txt) | Multi-line annotated examples. |
| [LDAP Injection/dump_data.txt](../LDAP%20Injection/dump_data.txt) | Annotated examples with repeated ellipses. |
| [Template Injection/Client Side Templete Injection/sandbox_escape_angularjs.txt](../Template%20Injection/Client%20Side%20Templete%20Injection/sandbox_escape_angularjs.txt) | Version-labelled examples; the same line can apply to different versions. |
| [Template Injection/Server Side Templete Injection/Twig/template_format.txt](../Template%20Injection/Server%20Side%20Templete%20Injection/Twig/template_format.txt) | Multi-line template source examples. |
| [Web Cache Deception/cache-poisoning.txt](../Web%20Cache%20Deception/cache-poisoning.txt) | Multi-line HTTP request examples. |
| [XML External Entities/attack.txt](../XML%20External%20Entities/attack.txt) | Multi-line XML examples. |

Repeated examples across different lists are also retained when their category or version context differs. For future additions, follow [CONTRIBUTING.md](../CONTRIBUTING.md).
