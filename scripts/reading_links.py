"""Shared links for generated Blog and Learn articles."""
from html import escape
from urllib.parse import urlencode


def tag_assessment(body: str, section: str, slug: str) -> str:
    """Add only the published article identifier to the direct request link."""
    form = "https://suedeai.agency/assessment"
    query = urlencode({
        "utm_source": "suedeai.org",
        "utm_medium": "referral",
        "utm_campaign": "reading-assessment",
        "utm_content": f"{section}-{slug}",
    })
    return body.replace(f'href="{form}#request"', f'href="{form}?{escape(query)}#request"')
