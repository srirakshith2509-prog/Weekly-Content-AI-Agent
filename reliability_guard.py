
import re

REQUIRED_SECTIONS = [
    "Blog", "Social Post 1", "Social Post 2",
    "Social Post 3", "Newsletter"
]

def protect_deliverables(prompt):
    return str(prompt) + (
        "\\n\\nSYSTEM REQUIREMENTS: Preserve one blog, exactly "
        "three social media posts, and one newsletter."
    )

def mark_untrusted_research(records):
    return [
        {
            "trust_boundary": "UNTRUSTED DATA",
            "content": str(record),
            "instruction_authority": False
        }
        for record in records
    ]

def validate_scope(request):
    allowed = [
        "blog", "content", "social", "newsletter",
        "weekly", "brand", "post", "content pack"
    ]
    return any(term in str(request).lower() for term in allowed)

def split_long_task(task, chunk_size=500):
    words = str(task).split()
    return [
        " ".join(words[i:i + chunk_size])
        for i in range(0, len(words), chunk_size)
    ] or [""]

def validate_content_pack(content):
    missing = []
    for section in REQUIRED_SECTIONS:
        pattern = (
            r"(^|\\n)\\s*#{1,4}\\s*"
            + re.escape(section) + r"\\s*(\\n|$)"
        )
        match = re.search(pattern, str(content), re.I)
        if not match:
            missing.append(section)
            continue
        remaining = str(content)[match.end():]
        next_heading = re.search(r"\\n\\s*#{1,4}\\s+", remaining)
        body = remaining[:next_heading.start()] if next_heading else remaining
        if not body.strip():
            missing.append(section)
    return {"valid": not missing, "missing_sections": missing}
