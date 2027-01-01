from dataclasses import dataclass, asdict

@dataclass
class JobListing:
    source: str
    title: str
    company: str
    location: str
    date_posted: str
    job_type: str
    salary_min: str
    salary_max: str
    currency: str
    job_url: str
    description: str
    social_caption: str = ""
    wp_status: str = "draft"

    def to_dict(self) -> dict:
        return asdict(self)
