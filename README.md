# LinkedIn Group Scraper (Python + Apify)

Wrapper for [`bhansalisoft/linkedin-group-scraper-api`](https://apify.com/bhansalisoft/linkedin-group-scraper-api). Pass a LinkedIn group search URL, run the Actor, and export the returned dataset to JSON.

## Install and configure

```bash
pip install -r requirements.txt
```

Set `APIFY_API_TOKEN`:

```cmd
set APIFY_API_TOKEN=YOUR_APIFY_API_TOKEN
```

PowerShell: `$env:APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"`  
Linux/macOS: `export APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"`

## Run

```bash
python linkedin_group_scraper.py --url "https://www.linkedin.com/search/results/groups/?keywords=group" --output groups.json
```

With options:

```bash
python linkedin_group_scraper.py --url "YOUR_LINKEDIN_GROUP_SEARCH_URL" --run-last --delay 3 --output output/groups.json
```

## Parameters

| Option | Default | Meaning |
|---|---|---|
| `--url` | Required | Search URL sent as `Linkedin_Search_URL`. |
| `--run-last` | False | Sets Actor `Run_Last` to true. |
| `--delay` | `2` | Actor `Delay` value. |
| `--output` | Timestamped file | JSON destination. |

## Python usage

```python
import os
from linkedin_group_scraper import LinkedInGroupScraper

scraper = LinkedInGroupScraper(os.environ["APIFY_API_TOKEN"])
result = scraper.scrape(
    linkedin_search_url="https://www.linkedin.com/search/results/groups/?keywords=group",
    run_last=False,
    delay="2",
    output_file="groups.json",
)
print(result["total_records"])
```

The Actor input uses `Linkedin_Search_URL`, `Run_Last`, and `Delay`. See the [Actor page](https://apify.com/bhansalisoft/linkedin-group-scraper-api).

## Output and troubleshooting

The JSON file contains the dataset records returned by the Actor. The wrapper does not alter the Actor's output schema. Check run status and logs in [Apify Console](https://console.apify.com/) if there are no records or an error.

## Responsible use

Use only data you are authorized to access. Follow LinkedIn and Apify terms and applicable privacy/data-protection laws. Do not access private data or bypass access controls.
