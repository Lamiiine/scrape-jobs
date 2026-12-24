import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from scraper.models import Job
from scraper.instagram import (
    build_caption,
    generate_carousel_slides,
    select_instagram_roles,
    _flag,
    _place,
    _salary_text,
)


def job(
    position,
    company="Anthropic",
    location="Berlin, Germany",
    evidence="confirmed",
    salary=None,
    reloc="",
    url="https://jobs.example.com/1",
    posted="2026-11-19T09:00:00Z",
    country="Germany",
):
    return Job(
        company=company,
        position=position,
        location=location,
        apply_url=url,
        post_date=posted[:10],
        posted_at=posted,
        valid_through="2027-01-01",
        sponsorship_evidence=evidence,
        sponsorship_quote="",
        visa="Visa sponsorship",
        reloc=reloc,
        contract="",
        source="test",
        link_status="alive",
        summary="",
        salary=salary,
        country=country,
    )


class FlagTests(unittest.TestCase):
    def test_country_code_to_flag(self):
        self.assertEqual(_flag("DE"), "🇩🇪")
        self.assertEqual(_flag("GB"), "🇬🇧")
        self.assertEqual(_flag("US"), "🇺🇸")

    def test_invalid_code_returns_globe(self):
        self.assertEqual(_flag(""), "🌍")
        self.assertEqual(_flag("XXX"), "🌍")
        self.assertEqual(_flag("1"), "🌍")


class PlaceTests(unittest.TestCase):
    def test_city_and_country(self):
        j = job("Eng", location="Berlin, Germany", country="Germany")
        place, code = _place(j)
        self.assertEqual(place, "Berlin, Germany")
        self.assertEqual(code, "DE")

    def test_country_only(self):
        j = job("Eng", location="Germany", country="Germany")
        place, code = _place(j)
        self.assertIn("Germany", place)


class SalaryTests(unittest.TestCase):
    def test_salary_range_rounded(self):
        text = _salary_text({"currency": "USD", "min": 100000, "max": 150000, "unit": "YEAR"})
        self.assertEqual(text, "$100k–$150k")

    def test_salary_single_value(self):
        text = _salary_text({"currency": "EUR", "min": 80000, "unit": "YEAR"})
        self.assertEqual(text, "€80k")

    def test_salary_uneven_range(self):
        text = _salary_text({"currency": "GBP", "min": 56100, "max": 64000, "unit": "YEAR"})
        self.assertEqual(text, "£56,100–£64,000")

    def test_hourly(self):
        text = _salary_text({"currency": "USD", "min": 50, "max": 75, "unit": "HOUR"})
        self.assertEqual(text, "$50–$75/hr")

    def test_no_salary(self):
        self.assertEqual(_salary_text(None), "")
        self.assertEqual(_salary_text({}), "")


class CaptionTests(unittest.TestCase):
    def test_caption_includes_job_highlights(self):
        jobs = [
            job("Engineer", company="Acme", location="Berlin, Germany"),
            job("Designer", company="Beta", location="London, UK"),
        ]
        caption = build_caption(jobs, date(2026, 12, 24))
        self.assertIn("2 visa-sponsored roles", caption)
        self.assertIn("December 24, 2026", caption)
        self.assertIn("Engineer @ Acme", caption)
        self.assertIn("visajobs.xyz", caption)
        self.assertIn("#visasponsorship", caption)

    def test_caption_truncates_long_list(self):
        jobs = [job(f"Role {i}", company=f"Co{i}", url=f"https://ex/{i}") for i in range(10)]
        caption = build_caption(jobs, date(2026, 12, 24))
        self.assertIn("...and 5 more!", caption)


class SlideGenerationTests(unittest.TestCase):
    def test_generates_cover_jobs_and_cta(self):
        with TemporaryDirectory() as tmpdir:
            output = Path(tmpdir)
            jobs = [
                job("Engineer", salary={"currency": "USD", "min": 100000, "max": 150000, "unit": "YEAR"}),
                job("Designer", company="Acme", reloc="Relocation"),
            ]
            slides = generate_carousel_slides(jobs, output, date(2026, 12, 24))

            # Cover + 2 jobs + CTA = 4 slides
            self.assertEqual(len(slides), 4)
            self.assertTrue(slides[0].path.name.startswith("slide_00_cover"))
            self.assertTrue(slides[-1].path.name.endswith("cta.jpg"))

            for slide in slides:
                self.assertTrue(slide.path.exists())
                self.assertTrue(slide.path.suffix == ".jpg")
                self.assertTrue(slide.alt_text)

    def test_max_job_slides(self):
        with TemporaryDirectory() as tmpdir:
            output = Path(tmpdir)
            jobs = [job(f"Role {i}", url=f"https://ex/{i}") for i in range(15)]
            slides = generate_carousel_slides(jobs, output, date(2026, 12, 24))

            # Cover + 8 jobs (max) + CTA = 10 slides
            self.assertEqual(len(slides), 10)


class SelectionTests(unittest.TestCase):
    def test_limits_per_company_when_variety_exists(self):
        # With enough variety, company limit is respected
        jobs = [
            job("Role A", company="Acme", url="https://ex/1", posted="2026-11-19T09:00:00Z"),
            job("Role B", company="Acme", url="https://ex/2", posted="2026-11-19T08:00:00Z"),
            job("Role C", company="Acme", url="https://ex/3", posted="2026-11-19T07:00:00Z"),
            job("Role D", company="Beta", url="https://ex/4", posted="2026-11-19T06:00:00Z"),
            job("Role E", company="Gamma", url="https://ex/5", posted="2026-11-19T05:00:00Z"),
        ]
        ledger = {"posted": {"instagram": []}}
        selected = select_instagram_roles(jobs, ledger, limit=4, per_company=2)
        companies = [j.company for j in selected]
        # With enough variety, should have at most 2 per company initially
        self.assertLessEqual(companies.count("Acme"), 2)
        self.assertEqual(len(selected), 4)

    def test_prefers_salaried_jobs(self):
        jobs = [
            job("No salary", url="https://ex/1"),
            job("Has salary", url="https://ex/2", salary={"currency": "EUR", "min": 80000, "unit": "YEAR"}),
        ]
        ledger = {"posted": {"instagram": []}}
        selected = select_instagram_roles(jobs, ledger, limit=2)
        # Salaried job should be first
        self.assertIsNotNone(selected[0].salary)

    def test_excludes_already_posted(self):
        jobs = [
            job("Posted", url="https://ex/posted"),
            job("New", url="https://ex/new"),
        ]
        ledger = {"posted": {"instagram": ["https://ex/posted"]}}
        selected = select_instagram_roles(jobs, ledger, limit=2)
        self.assertEqual(len(selected), 1)
        self.assertEqual(selected[0].position, "New")


if __name__ == "__main__":
    unittest.main()
