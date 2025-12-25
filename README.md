# Autopost

> **⚠️ Disclaimer:** This is an old archived project from 2023 that was previously in production. It is not my most polished code, but it worked at the time. The code is provided "as-is" for educational and archival purposes and may require non-trivial modifications before it is suitable for your use. A rewrite of this project with better architecture will be considered in the future.

## Overview

**Autopost** is a Discord bot-based automation system for Instagram content management. It provides a comprehensive suite of tools for collecting, scheduling, and automatically posting Instagram content through Discord commands. The bot allows users to manage multiple Instagram accounts, collect posts from target users, schedule automated posting with customizable intervals, and manage media libraries—all through an intuitive Discord interface.

### Core Capabilities

- **Instagram Account Management**: Add, configure, and manage multiple Instagram accounts through Discord
- **Automated Content Collection**: Scrape and collect posts from target Instagram users based on customizable filters (likes, comments, media type)
- **Scheduled Posting**: Automatically post collected content at configurable intervals with smart rate limiting
- **Manual Posting**: Upload and post custom media directly through Discord attachments
- **Auto-Refill System**: Automatically replenish post queues by collecting from configured target accounts
- **Comprehensive State Management**: Track collecting, posting, and deletion states across all managed accounts
- **User Authorization System**: Time-based user authorization with expiration tracking
- **Admin Controls**: Full administrative commands for user management and bot configuration

## Architecture

### Project Structure

```
autopost/
├── client/                    # Discord bot client and Instagram automation
│   ├── main.py               # Bot entry point and event handlers
│   ├── client.py             # Main Client class with Instagram API integrations
│   ├── configs.py            # Bot configuration and environment setup
│   ├── utils.py              # Helper functions and utilities
│   ├── decorators.py         # Command decorators (@authed, @loggedin, etc.)
│   ├── extractors.py         # Media extraction and processing utilities
│   ├── exceptions.py         # Custom exception classes
│   │
│   ├── api/                  # Instagram API integrations
│   │   ├── actions/
│   │   │   ├── poster.py     # Posting logic and scheduling
│   │   │   ├── searcher.py   # Content collection and searching
│   │   │   └── deleter.py    # Post deletion functionality
│   │   ├── login/            # Instagram authentication
│   │   │   ├── login.py      # Main login flow
│   │   │   ├── challenge.py  # Challenge handling
│   │   │   └── private.py    # Private API interactions
│   │   └── mixins/           # Media type handlers
│   │       ├── photo.py      # Photo upload handling
│   │       ├── video.py      # Video upload handling
│   │       ├── clip.py       # Reel/clip handling
│   │       └── album.py      # Album/carousel handling
│   │
│   ├── commands/             # Discord bot commands
│   │   ├── start.py          # Collection and posting commands (!collect, !post)
│   │   ├── manual.py         # Manual upload commands (!upload, !post)
│   │   ├── settings.py       # Configuration commands (!delay, !auto, !caps, etc.)
│   │   └── admin.py          # Admin commands (!auth, !unauth, !renew)
│   │
│   ├── database/             # Database controllers
│   │   ├── datacontroller.py # Main database interface
│   │   ├── accountdata.py    # Instagram account data management
│   │   ├── customerdata.py   # Discord user authorization data
│   │   ├── userdata.py       # Instagram user metadata
│   │   └── logdata.py        # Posting logs and history
│   │
│   ├── models/               # Data models and schemas
│   │   ├── account.py        # Instagram account model
│   │   ├── customer.py       # Discord user/customer model
│   │   ├── user.py           # Instagram user model
│   │   ├── media.py          # Media/post model
│   │   ├── state.py          # State tracking (collecting, posting, deleting)
│   │   ├── context.py        # Discord context wrapper
│   │   ├── postconfigs.py    # Post configuration settings
│   │   ├── target.py         # Target user configuration
│   │   └── enums/            # Enumeration types
│   │
│   ├── interfaces/           # Discord UI components
│   │   ├── disc.py           # Discord embed builders
│   │   └── props.py          # Property accessors
│   │
│   └── resources/
│       ├── configs.json      # Static configuration
│       └── proxies.txt       # Proxy list (if used)
│
└── server/                   # Optional API server (FastAPI/similar)
    ├── main.py              # Server entry point
    ├── routes/              # API endpoints
    └── models/              # Shared data models
```

### Technology Stack

- **Discord Bot Framework**: `discord.py` (command-based bot with slash command support)
- **Instagram API**: Custom private API client with authentication and media handling
- **Media Storage**: Cloudinary for temporary media hosting and transformation
- **Database**: (Implementation varies - likely JSON file-based or SQLite)
- **Environment Management**: `python-dotenv` for configuration
- **Async Runtime**: `asyncio` for concurrent account management

## Quick Start

### Prerequisites

- Python 3.8+ 
- Discord Bot Application (from Discord Developer Portal)
- Cloudinary account (for media hosting)
- Instagram account(s) to manage

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd autopost
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -U discord.py python-dotenv cloudinary aiohttp requests
   # Additional dependencies may be required - check for import errors
   ```

4. **Configure environment variables**
   
   Create a `.env` file in the project root:
   ```env
   BOT_TOKEN=your_discord_bot_token_here
   API_KEY=your_cloudinary_api_key
   API_SECRET=your_cloudinary_api_secret
   CLOUD_NAME=your_cloudinary_cloud_name
   ```

5. **Set up Discord Bot**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a new application
   - Navigate to "Bot" section and create a bot
   - Enable "Server Members Intent" under Privileged Gateway Intents (required!)
   - Copy the bot token and add it to your `.env` file
   - Invite the bot to your server with appropriate permissions (Send Messages, Embed Links, Attach Files, Manage Messages)

6. **Run the bot**
   ```bash
   cd client
   python3 main.py
   ```

   You should see `> Ready` when the bot successfully connects.

---

## Features & Commands

### Command Prefix

All commands use the `,` (comma) prefix. The default `help` command is disabled.

### Admin Commands (Requires Administrator Permission)

- **`,auth <@user> <months>`** - Authorize a Discord user to use the bot for a specified duration
- **`,unauth <@user>`** - Remove authorization from a Discord user
- **`,renew <@user> <months>`** - Renew/extend authorization for an existing user
- **`,state <username>`** - Clear the state for an Instagram account (useful for debugging stuck states)

### Account Management Commands

- **`,add <username> <password>`** - Add an Instagram account to the bot (requires authorization)
- **`,remove <username>`** - Remove an Instagram account from management
- **`,accounts`** - List all Instagram accounts you're managing
- **`,login <username>`** - Force re-login to an Instagram account

### Content Collection Commands

- **`,collect <username> <target_user>`** - Collect posts from a target Instagram user
  - The bot will scrape posts from `target_user` and add them to `username`'s posting queue
  - Filters posts based on configured likes/comments thresholds
  
- **`,add_target <username> <target_user1> <target_user2> ...`** - Add target users for auto-refill
  - When auto-refill is enabled, the bot will automatically collect from these targets
  
- **`,targets <username>`** - View configured auto-refill targets for an account
- **`,remove_target <username> <target_user>`** - Remove a target from auto-refill list

### Posting Commands

- **`,start <username>`** - Start automated posting from the queue
  - Posts will be published at intervals defined by the delay setting
  - Continues until queue is empty or manually stopped
  
- **`,stop <username>`** - Stop automated posting
- **`,pause <username>`** - Pause posting (can be resumed)
- **`,resume <username>`** - Resume paused posting
- **`,skip <username>`** - Skip the current post in queue
- **`,queue <username>`** - View the current posting queue

### Manual Upload Commands

- **`,upload <username> [caption]`** - Upload media directly from Discord attachment
  - Attach an image or video to your message
  - Media is added to the front of the posting queue
  
- **`,post <username> [caption]`** - Immediately post media from Discord attachment
  - Attach an image or video to your message
  - Posts immediately without queueing

### Configuration Commands

- **`,delay <username> <minutes>`** - Set posting interval in minutes
  - Example: `,delay myaccount 60` sets 1-hour intervals between posts
  - Default: 60 minutes (3600 seconds)
  
- **`,auto <username>`** - Toggle auto-refill mode
  - When enabled, automatically collects posts from configured targets when queue runs low
  - Requires targets to be set with `,add_target`
  
- **`,relogin <username>`** - Toggle automatic re-login on session expiration
  
- **`,use_tags <username>`** - Toggle hashtag usage in posts
  - Prompts for hashtag sets separated by `:`
  - Example: `#love #instagood : #photooftheday #beautiful`
  
- **`,caps <username>`** - Toggle custom caption usage
  - When enabled, uses custom captions instead of original post captions
  - Prompts for caption sets separated by `:`
  
- **`,reels_mode <username>`** - Toggle reels mode
  - When enabled, converts photos to 1-second reels
  
- **`,settings <username>`** - View all current settings for an account

### Content Management

- **`,clear <amount>`** - Clear messages in current channel (default: 5)
- **`,posts <username>`** - View post statistics
- **`,logs <username>`** - View posting history/logs

---

## How It Works

### Workflow Overview

1. **Authorization**: Admin authorizes Discord users with time-limited access
2. **Account Setup**: Authorized users add their Instagram accounts to the bot
3. **Target Configuration**: Users configure target Instagram accounts to collect content from
4. **Collection**: Bot scrapes posts from target accounts based on filters (likes, comments, media type)
5. **Queue Management**: Collected posts are added to account-specific queues
6. **Automated Posting**: Bot posts content at configured intervals with smart rate limiting
7. **Auto-Refill**: When queue runs low, bot automatically collects more content from targets

### State Management

The bot tracks three primary states for each account:

- **CollectingState**: Active when scraping posts from target users
- **PostingState**: Active when automatically posting from queue
- **DeletingState**: Active when removing posts from Instagram

These states are persisted and restored on bot restart, allowing operations to continue seamlessly.

### Media Handling

- **Storage**: Media is temporarily uploaded to Cloudinary for processing
- **Types Supported**: Photos, Videos, Reels, Albums/Carousels
- **Transformations**: Automatic thumbnail generation, aspect ratio validation
- **Cleanup**: Media URLs are cleaned up after posting

### Rate Limiting & Safety

- Configurable delays between posts (default 1 hour + random 0-5 minutes)
- Automatic detection of action blocks and rate limits
- 3-hour cooldown on rate limit detection
- Strike detection with manual appeal flow
- Challenge code handling for 2FA/verification

---

## Configuration

### Post Configuration Options

Each Instagram account has customizable posting configurations (`PostConfigs`):

```python
reels_mode: bool = True          # Convert photos to 1-second reels
use_tags: bool = True             # Append hashtags to posts
repost_caption: bool = False      # Use custom captions instead of originals
auto_refill: bool = False         # Automatically collect more posts when low
auto_refill_number: int = 10      # Number of posts to collect during refill
auto_refill_likes: int = 1000     # Minimum likes filter for collection
auto_refill_comments: int = 1      # Minimum comments filter
auto_refill_targets: List[Target] # List of target users to collect from
hashtags: List[str]               # Hashtag sets to rotate through
captions: List[str]               # Custom caption sets to rotate through
types: List[MediaTypes]           # Media types to collect (ALBUM, PIC, REEL)
delay: int = 3600                 # Seconds between posts (default 1 hour)
```

### Environment Variables

Required in `.env` file:

```env
BOT_TOKEN=your_discord_bot_token_here
API_KEY=your_cloudinary_api_key
API_SECRET=your_cloudinary_api_secret
CLOUD_NAME=your_cloudinary_cloud_name
```

### Additional Configuration

- **`client/resources/configs.json`**: Static bot configuration
- **`client/resources/proxies.txt`**: Proxy list for Instagram requests (optional)

---

## Discord Integration (discord.py)

This project uses `discord.py` (the `discord` package and `discord.ext.commands`) as the interface layer.

### Key Implementation Details

- **Bot Instance**: Created in `client/configs.py` with `command_prefix=","`
- **Intents**: Uses `discord.Intents.default()` + `intents.members = True`
  - **Important**: "Server Members Intent" must be enabled in Discord Developer Portal
- **Events**: 
  - `on_ready`: Calls `restore()` to resume all in-progress operations
  - `on_command_error`: Silently ignores `CommandNotFound` errors
- **Decorators**: Custom decorators for authorization (`@authed`) and login state (`@loggedin`)

### Required Bot Permissions

- Send Messages
- Embed Links
- Attach Files
- Manage Messages (for `,clean` command)
- Read Message History

---

## Troubleshooting

### Common Issues

**Bot doesn't respond to commands**
- Verify bot is online and `> Ready` appears in console
- Check command prefix is `,` (comma)
- Ensure you're authorized (admin must run `,auth` first)

**"Server Members Intent" error**
- Go to Discord Developer Portal → Your App → Bot
- Enable "Server Members Intent" under Privileged Gateway Intents
- Restart the bot

**Instagram login fails**
- Instagram may require 2FA/challenge codes - bot will prompt in Discord
- Try `,relogin <username>` to force a fresh login
- Check Instagram hasn't flagged the account for suspicious activity

**Action blocked/rate limited**
- Bot automatically waits 3 hours when rate limited
- Reduce posting frequency with `,delay <username> <higher_minutes>`
- Ensure delays between posts are realistic (avoid < 30 minutes)

**Media upload fails**
- Verify Cloudinary credentials in `.env` are correct
- Check media aspect ratio is Instagram-compatible
- Ensure video duration is under Instagram's limits

---

## Contributing

Improvements, modernization, and dependency updates are welcome.

---

## License

This project is provided under the included **Non-Commercial License**. You are free to use, modify, and distribute the software for non-commercial purposes only. Commercial use, sale, or redistribution as part of a paid product/service is prohibited.

See [`LICENSE.md`](LICENSE.md) for full terms.

---

**⚠️ Important Notes:**
- This project is for educational purposes only - use at your own risk
- I am not responsible for any consequences of using this software






