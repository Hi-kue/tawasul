<div align="start">
  <img src="./.github/assets/atc-logo.webp" alt="Tawasul Logo" width="200" height="200"/>
</div>

# Tawasul

Tawasul is a lightweight discord bot that monitors the official
ATC job portal and sends instant notifications when new job
openings are posted.

Built for ATC, it checks for updates at regular intervals, extracting
key details about the job board and delivers alerts via a preferred
channel within the Discord server.

## Table of Contents

- [Tawasul](#tawasul)
  - [Table of Contents](#table-of-contents)
  - [Features](#features)
  - [Installation](#installation)
    - [Environment Variables](#environment-variables)
  - [Usage](#usage)
  - [Contributing](#contributing)

## Features

- **Job Monitoring**: Monitors LinkedIn and Tally.so for new job postings
- **Discord Notifications**: Sends instant alerts to designated Discord channels via webhooks
- **Channel Support**: Separate notifications for JOB_BOARD and INTERNSHIP channels
- **Configurable Polling**: Regular interval checks for new postings

## Installation

1. Clone the repository:

```bash
git clone https://github.com/hikues-forge/Tawasul.git
cd Tawasul/apps/bot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the environment sample:

```bash
cp .env.sample .env
```

4. Configure your environment variables in `.env`

### Environment Variables

| Variable                    | Description                                                        |
|-----------------------------|--------------------------------------------------------------------|
| `DISCORD_BOT_TOKEN`         | Your Discord bot token                                            |
| `ATC_JOBS_BOARD_WEBHOOK`   | Webhook URL for job board channel                                 |
| `ATC_INTERNSHIPS_WEBHOOK`  | Webhook URL for internships channel                               |
| `LINKEDIN_API_KEY`         | LinkedIn API key (optional)                                       |
| `TALLY_SO_ENDPOINT`        | Tally.so endpoint URL for job postings                             |
| `POLLING_INTERVAL`         | Interval in seconds between job checks (default: 300)            |

## Usage

Run the bot:

```bash
python main.py
```

The bot will automatically start monitoring the configured endpoints
and send notifications to the specified Discord channels when new
job postings are detected.

## Contributing

Contributions are welcome! Please read our [CONTRIBUTING.md](/.github/CONTRIBUTING.md) file for guidelines.
