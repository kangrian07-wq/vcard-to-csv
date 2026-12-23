# vcard-to-csv

Convert vCard (`.vcf`) contact exports — what phones and mail apps
produce — into a CSV a spreadsheet can open: name, phone(s), email(s),
organization, title. Handles folded lines, `TYPE=` parameters, and
files with many cards. Runs fully offline; your contacts never leave
your machine. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/vcard-to-csv
cd vcard-to-csv
python3 vcard_to_csv.py examples/contacts.vcf
python3 vcard_to_csv.py contacts.vcf -o contacts.csv
```

## Tests

```bash
python3 -m unittest -v
```
