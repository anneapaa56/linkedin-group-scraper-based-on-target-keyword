import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from apify_client import ApifyClient


class LinkedInGroupScraper:
    ACTOR_ID = "bhansalisoft/linkedin-group-scraper-api"

    def __init__(self, api_token):
        if not api_token:
            raise ValueError("Apify API token is required.")
        self.client = ApifyClient(api_token)

    def scrape(self, linkedin_search_url, run_last=False, delay="2", output_file=None):
        if not linkedin_search_url:
            raise ValueError("linkedin_search_url is required.")
        run_input = {
            "Linkedin_Search_URL": linkedin_search_url,
            "Run_Last": bool(run_last),
            "Delay": str(delay),
        }

        print("Starting Actor:", self.ACTOR_ID)
        run = self.client.actor(self.ACTOR_ID).call(run_input=run_input)
        if not run:
            raise RuntimeError("Apify Actor did not return a run.")

        dataset_id = run.get("defaultDatasetId") or run.get("default_dataset_id")
        if not dataset_id:
            raise RuntimeError("No default dataset ID returned. Check the Actor run in Apify Console.")

        records = list(self.client.dataset(dataset_id).iterate_items())
        if not output_file:
            output_file = "linkedin_group_scraper_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".json"

        path = Path(output_file)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=4)

        result = {
            "success": True,
            "run_id": run.get("id"),
            "dataset_id": dataset_id,
            "dataset_url": "https://console.apify.com/storage/datasets/" + dataset_id,
            "total_records": len(records),
            "output_file": str(path.resolve()),
            "data": records,
        }
        print("Dataset:", result["dataset_url"])
        print("Records:", len(records))
        print("JSON saved:", result["output_file"])
        return result


def main():
    p = argparse.ArgumentParser(description="Run LinkedInGroupScraper and export Actor dataset to JSON.")
    p.add_argument("--url", required=True, help="LinkedIn group search URL")
    p.add_argument("--run-last", action="store_true")
    p.add_argument("--delay", default="2")
    call = dict(linkedin_search_url=a.url, run_last=a.run_last, delay=a.delay, output_file=a.output)
    p.add_argument("--output", default=None, help="JSON output path.")
    a = p.parse_args()

    token = os.getenv("APIFY_API_TOKEN")
    if not token:
        p.error("Set APIFY_API_TOKEN environment variable first.")

    scraper = LinkedInGroupScraper(token)
    result = scraper.scrape(**call)
    summary = {k: result[k] for k in ("success", "run_id", "dataset_id", "total_records", "output_file")}
    print(json.dumps(summary, indent=4))


if __name__ == "__main__":
    main()
