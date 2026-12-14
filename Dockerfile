# Test runner image: Python + Chromium + ChromeDriver (headless)
FROM python:3.12-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends chromium chromium-driver \
 && rm -rf /var/lib/apt/lists/*

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER_PATH=/usr/bin/chromedriver \
    HOME=/tmp \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /tests
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY tests/ ./tests/
COPY pytest.ini .

CMD ["pytest", "-v", "--junitxml=reports/results.xml", "--html=reports/report.html", "--self-contained-html"]
