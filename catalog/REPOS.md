# Repo Radar catalog

Generated from `catalog/repos.json` by `radar.py build`. Don't edit by hand.
While building, search it with `python radar.py find <words>`.

## a. Data collection

### [ArthurHeitmann/arctic_shift](https://github.com/ArthurHeitmann/arctic_shift) · evergreen · click and use · status: new
- **What:** Arctic Shift: an archive of Reddit posts and comments with a web search page and a download tool for whole subreddits.
- **Why for you:** Search years of r/IndianSkincareAddicts or r/india threads by keyword in the browser and download them as files for tension mining.
- **Public why:** The easiest way to search and download historical Reddit posts and comments without writing code.
- **Jobs:** collect consumer voice, find data
- **Use when:** mining a subreddit's history, keyword search across Reddit by date, bulk download for analysis
- **Pairs with:** digitalmethodsinitiative/4cat, HumanSignal/label-studio
- **First try:** Open the Arctic Shift search page, pick a subreddit, search a brand or category word for the last year, and download the results. (https://arctic-shift.photon-reddit.com/search)

### [ccbogel/QualCoder](https://github.com/ccbogel/QualCoder) · evergreen · install once · status: new
- **What:** A desktop app for tagging themes in interview transcripts, open-ended survey answers and images, like a free NVivo.
- **Why for you:** A proper place to code interview transcripts and open-ends into tensions, then count how often each theme shows up.
- **Public why:** Free qualitative analysis software for coding interviews and open-ended answers into themes, with a Windows installer.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** coding interview transcripts, grouping open-ended survey answers, theme counts for a qual report
- **Pairs with:** kaixxx/noScribe, LimeSurvey/LimeSurvey
- **First try:** Install from the releases page, start a project, import one transcript and highlight three quotes under a code like 'price worry'.

### [context-dot-dev/enrichable](https://github.com/context-dot-dev/enrichable) · new · click and use · status: new
- **What:** An AI spreadsheet: describe the companies or people you want, then add a column with a plain-English question and it researches every row on the live web, with sources.
- **Why for you:** A new way to collect market data: e.g. list every D2C snack brand, then ask each row 'price per 100g?' or 'sold on quick commerce?' instead of hand-googling.
- **Public why:** Build a research table without googling row by row: list the companies you care about, ask one question per column, get sourced answers.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** building a competitor list, collecting brand or pricing data, market mapping
- **Pairs with:** dansugc/reverse-engineer-marketing, SamuelZ12/research-sources
- **First try:** Use the free web version with one small list of 20 brands and one question column. (https://www.enrichable.io)

### [digitalmethodsinitiative/4cat](https://github.com/digitalmethodsinitiative/4cat) · evergreen · needs setup · status: new
- **What:** A browser-based research tool to collect and analyse social media data, with built-in word counts, top hashtags and charts.
- **Why for you:** Load what Zeeschuimer captured and get quick word and hashtag breakdowns per category without writing analysis code.
- **Public why:** A research workbench for social media posts: import, filter and analyse with ready-made steps in the browser.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** analysing a pile of social posts, top words and hashtags for a category, comparing brands' social chatter
- **Pairs with:** digitalmethodsinitiative/zeeschuimer
- **First try:** Ask Claude Code to install it with Docker, open localhost, import a Zeeschuimer export and run the 'most-used words' step.

### [digitalmethodsinitiative/zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) · evergreen · install once · status: new
- **What:** A Firefox extension that quietly saves the posts you scroll past on Instagram, TikTok, X and other sites, so you can export them.
- **Why for you:** Capture Instagram or TikTok posts and comments on a category (e.g. hair oil, protein) just by browsing, for the tension layer, with no scraping code.
- **Public why:** Collect social media posts for research simply by browsing, from a university research group, no code or API keys.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** need Instagram or TikTok posts on a topic, studying a brand's social content, no API access
- **Pairs with:** digitalmethodsinitiative/4cat
- **First try:** Install the signed .xpi from the releases page in Firefox, turn capture on, scroll a hashtag on Instagram for 5 minutes, then export.

### [egbertbouman/youtube-comment-downloader](https://github.com/egbertbouman/youtube-comment-downloader) · evergreen · install once · status: new
- **What:** A small tool that downloads all comments from a YouTube video into a CSV or JSON file, with no API key.
- **Why for you:** Pull comments from product review and haul videos for RevProject's YouTube checks in one line.
- **Public why:** Get every comment on a YouTube video into a spreadsheet without an API key.
- **Jobs:** collect consumer voice
- **Use when:** reading reactions to a product review video, comments on a brand's ad, quick YouTube consumer voice
- **Pairs with:** ccbogel/QualCoder
- **First try:** Ask Claude Code to run 'pip install youtube-comment-downloader' and download one review video's comments to CSV, then open it in Excel.

### [formbricks/formbricks](https://github.com/formbricks/formbricks) · evergreen · click and use · status: new
- **What:** The open-source alternative to Qualtrics: surveys, in-app and website pop-up questions, link surveys, with a free cloud plan.
- **Why for you:** The standard way to put a question inside your own app or site and collect answers you own.
- **Public why:** Free, open survey tool: ask questions by link or inside your own app and keep the answers.
- **Jobs:** collect consumer voice
- **Use when:** adding a survey to an app, collecting user feedback, running a quick consumer poll
- **Pairs with:** SamuelZ12/research-sources
- **First try:** Make one link survey on the free cloud plan and share it with five people. (https://formbricks.com)

### [FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS) · evergreen · needs setup · status: new
- **What:** FreshRSS: a self-hosted feed reader that pulls news, blogs and alert feeds into one place, with tags and search.
- **Why for you:** One inbox for brand and category mentions (Google Alerts feeds, RSS-Bridge Reddit searches, trade news) to scan before writing digests.
- **Public why:** A mature, free feed reader you host yourself, good for keeping an eye on a brand or category.
- **Jobs:** study a brand or market, collect consumer voice
- **Use when:** monitoring brand or competitor mentions, following trade news in one place, building a daily reading list
- **Pairs with:** RSS-Bridge/rss-bridge
- **First try:** Open demo.freshrss.org, add a Google News RSS search feed for a brand name, and watch the stories arrive. (https://demo.freshrss.org)

### [getfider/fider](https://github.com/getfider/fider) · evergreen · click and use · status: new
- **What:** A public board where users post ideas and vote on what they want next.
- **Why for you:** Let players of a musing app vote on the next feature or level instead of guessing.
- **Public why:** A simple idea-and-vote board for collecting and ranking feedback from your users.
- **Jobs:** collect consumer voice, build an app faster
- **Use when:** users asking for features, ranking what to build next, public feedback page
- **Pairs with:** umami-software/umami
- **First try:** Create a free board on fider.io, post three feature ideas and share the link with testers. (https://fider.io)

### [getmaxun/maxun](https://github.com/getmaxun/maxun) · evergreen · click and use · status: new
- **What:** A point-and-click web data tool: record what you want from a page once, and it pulls the data into a table and can repeat on a schedule.
- **Why for you:** Pull product listings, prices or ratings from e-commerce or quick-commerce pages into a sheet without writing a scraper.
- **Public why:** Get data off websites by clicking on what you want, with a hosted app or self-hosted, no scraping code.
- **Jobs:** find data, study a brand or market
- **Use when:** need a table of products from a site, repeat the same pull weekly, no coding scraper
- **Pairs with:** dgtlmoon/changedetection.io
- **First try:** Sign up at app.maxun.dev, record a robot on a product listing page capturing name and price, and export the CSV. (https://app.maxun.dev)

### [gosom/google-maps-scraper](https://github.com/gosom/google-maps-scraper) · evergreen · install once · status: new
- **What:** A tool with a simple web page that turns a Google Maps search into a spreadsheet of places, ratings and reviews.
- **Why for you:** Map salons, chemists or kirana-adjacent stores in a city and read their reviews for retail and category work.
- **Public why:** Turn any Google Maps search (e.g. 'salons in Chennai') into a CSV of businesses, ratings and reviews, via a local web page.
- **Jobs:** collect consumer voice, find data, study a brand or market
- **Use when:** mapping stores or outlets in a city, reading local business reviews, retail coverage check
- **First try:** Download the Windows binary from releases, open its web UI, search 'salons in Chennai' with a small limit and download the CSV.
- **Notes:** Scraping Google Maps may break Google's terms; fine for small personal research, not for a product.

### [heyform/heyform](https://github.com/heyform/heyform) · evergreen · click and use · status: new
- **What:** A Typeform-style tool for one-question-at-a-time forms, quizzes and polls, with a free hosted version.
- **Why for you:** Quick concept tests or quiz-style screeners for a musing app (e.g. a notice-period 'how ready are you to quit' quiz) without paying for Typeform.
- **Public why:** Friendly conversational forms and quizzes you can build in minutes, hosted or self-hosted, as a free Typeform alternative.
- **Jobs:** collect consumer voice, build an app faster
- **Use when:** quick concept or name test, quiz or poll for an app launch, short feedback form
- **Pairs with:** umami-software/umami
- **First try:** Sign up at my.heyform.net, build a 5-question concept test and send the link to three friends. (https://my.heyform.net)

### [hhursev/recipe-scrapers](https://github.com/hhursev/recipe-scrapers) · evergreen · install once · status: new
- **What:** A Python library that pulls the title, ingredients, steps and timings out of recipe pages on hundreds of cooking websites.
- **Why for you:** Clean recipe data from links for any food app idea.
- **Public why:** Lets users paste a recipe link and get clean ingredients and steps in your app, without writing a reader for each site.
- **Jobs:** build an app faster, find data
- **Use when:** users paste recipe links, need ingredient lists from websites
- **Pairs with:** mealie-recipes/mealie
- **First try:** pip install recipe-scrapers, then pull the ingredients from one recipe URL. (https://docs.recipe-scrapers.com/)

### [hiroi-sora/Umi-OCR](https://github.com/hiroi-sora/Umi-OCR) · evergreen · install once · status: new
- **What:** A free offline Windows app that reads text from screenshots, photos and PDFs, including batch jobs.
- **Why for you:** Read text off shelf photos, pack backs, receipts or screenshots of app reviews in bulk, offline.
- **Public why:** Unzip-and-run offline OCR for screenshots, photos and PDFs, with batch mode and no account.
- **Jobs:** find data, collect consumer voice
- **Use when:** text from shelf or pack photos, batch screenshots of reviews, receipts to text
- **First try:** Download the release zip, run Umi-OCR.exe, switch the interface to English and drop in a photo of a product label.

### [instaloader/instaloader](https://github.com/instaloader/instaloader) · evergreen · install once · status: new
- **What:** Instaloader saves public Instagram posts with their captions, comments and hashtags to your computer.
- **Why for you:** Pull captions and comments from a D2C brand's or hashtag's public posts to study claims and audience reactions; Instagram's terms limit automated collection, so keep it small and public-only.
- **Public why:** A widely used tool to save public Instagram posts and comments for research; respect Instagram's terms.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** studying a brand's Instagram content, reading comments on a hashtag, archiving competitor posts
- **Pairs with:** yt-dlp/yt-dlp
- **First try:** Ask Claude Code to run `pip install instaloader` then `instaloader --comments --no-videos <public brand profile>` and summarise the captions.
- **Notes:** Instagram changes often break it, and Instagram's terms apply; for small personal research only.

### [kaixxx/noScribe](https://github.com/kaixxx/noScribe) · evergreen · install once · status: new
- **What:** A desktop app that turns interview recordings into text on your own computer, labelling who said what, with an editor to fix mistakes.
- **Why for you:** Turns consumer interviews or FGD recordings into text for the qual side of RevProject without uploading anything to the cloud.
- **Public why:** Free, private interview transcription with speaker labels, built for qualitative researchers.
- **Jobs:** collect consumer voice
- **Use when:** transcribing consumer interviews, focus group recordings, audio must stay private
- **First try:** Download the Windows installer from noscribe.de, load a 5-minute voice memo, tick speaker detection and run it. (https://noscribe.de)

### [LimeSurvey/LimeSurvey](https://github.com/LimeSurvey/LimeSurvey) · evergreen · install once · status: new
- **What:** A full survey tool for long questionnaires with skip logic, quotas, many languages and exports to Excel or SPSS.
- **Why for you:** When a RevProject tension needs a proper quant check (hundreds of consumers, Hindi/Tamil versions, branching), this is the serious option beyond quick forms.
- **Public why:** The long-running free survey tool for real research questionnaires, with logic, quotas and multi-language support.
- **Jobs:** collect consumer voice
- **Use when:** running a structured consumer survey, need skip logic and quotas, survey in several Indian languages
- **First try:** Start a free cloud trial on limesurvey.org, pick a template survey, add one question with a skip rule and preview it on your phone. (https://www.limesurvey.org)

### [mediacloud/web-search](https://github.com/mediacloud/web-search) · evergreen · click and use · status: new
- **What:** Media Cloud search: a free research site to count and read news stories mentioning any word across thousands of news sources, by country and date.
- **Why for you:** Chart how often a brand, category or ingredient shows up in Indian news over time, a quick 'is this trend real?' check before a deck.
- **Public why:** A free, research-grade news search that shows coverage volume over time and lets you download story lists.
- **Jobs:** study a brand or market, find data
- **Use when:** checking if a trend is rising in news, comparing brand coverage, finding stories on a topic by country
- **Pairs with:** FreshRSS/FreshRSS, googletrends/data
- **First try:** Sign up free on search.mediacloud.org, pick the India national collection, search a category word for the last 12 months and look at the attention chart. (https://search.mediacloud.org)
- **Notes:** Few stars because it is the code behind search.mediacloud.org, a long-running research service; use the website.

### [RSS-Bridge/rss-bridge](https://github.com/RSS-Bridge/rss-bridge) · evergreen · click and use · status: new
- **What:** RSS-Bridge makes a feed out of sites that don't offer one, such as a subreddit search, a YouTube channel or a Telegram channel.
- **Why for you:** Turn a brand-name search on Reddit or a competitor's YouTube channel into a feed you can watch, feeding a mention tracker or the Daily Reader.
- **Public why:** Free feeds for hundreds of sites without RSS, through a public web page.
- **Jobs:** collect consumer voice, study a brand or market, automate routine work
- **Use when:** tracking brand mentions on Reddit, following a competitor's channel, making a feed for a site without one
- **Pairs with:** FreshRSS/FreshRSS, n8n-io/n8n
- **First try:** Open the public instance, choose the Reddit bridge, enter a brand name as a search, and copy the feed link into any feed reader. (https://rss-bridge.org/bridge01/)

### [SamuelZ12/research-sources](https://github.com/SamuelZ12/research-sources) · new · install once · status: new
- **What:** A small tool that reads what web search misses (Reddit, X, Hacker News, YouTube, app store and more) and returns clean text with author, date and engagement. No API keys.
- **Why for you:** Consumer voice from Reddit, YouTube and app reviews without writing a scraper. Claude Code can install it and call it for you.
- **Public why:** Read Reddit, YouTube and app reviews in bulk to hear what real people say, without writing a scraper.
- **Jobs:** collect consumer voice
- **Use when:** collecting consumer comments, reading Reddit or YouTube threads, app store review research
- **Pairs with:** context-dot-dev/enrichable, formbricks/formbricks
- **First try:** Ask Claude Code to install it and run an app store and Reddit check on one topic you care about.

### [ScrapeAtlas/social-media-agent-skills](https://github.com/ScrapeAtlas/social-media-agent-skills) · new · install once · status: new
- **What:** A set of research skills for AI assistants: mine comments, find outlier posts, read Reddit threads, tear down ad libraries and run social listening across 40+ platforms, with every claim linked to its source.
- **Why for you:** Social listening is your top lane-a priority: the comment-mining and reddit-research skills hand back verbatim consumer language and complaints, the raw material for tension hunting in a category.
- **Public why:** Turns 'go read what people say about X on Reddit, YouTube and Instagram' into a cited voice-of-customer report instead of hours of scrolling.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** I want to know what customers complain about in a category, I want hooks and angles from top-performing posts, I want to tear down a competitor's ads
- **First try:** Install the plugin, sign in once (free credits), and run comment-mining on one YouTube review video in a category you know. (https://scrapeatlas.com)

### [umami-software/umami](https://github.com/umami-software/umami) · evergreen · click and use · status: new
- **What:** Simple, cookie-free website analytics that shows visitors, pages, sources and events on one clean dashboard.
- **Why for you:** Drop one script tag into last-bencher, frontrow or any Vercel musing and see who plays and where they drop off.
- **Public why:** Privacy-friendly analytics for your own site or app, a simple alternative to Google Analytics, with a free cloud tier.
- **Jobs:** build an app faster, find data
- **Use when:** launching a small app, which pages or screens people use, no cookie banner wanted
- **Pairs with:** getfider/fider, heyform/heyform
- **First try:** Sign up for Umami Cloud, add your Vercel site, and ask Claude Code to paste the tracking script into the app's head. (https://umami.is)

### [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) · evergreen · install once · status: new
- **What:** yt-dlp downloads videos plus their comments, captions and details from YouTube and many other sites, saving them as files Claude can read.
- **Why for you:** Claude Code can pull every comment and auto-caption from a category's top review videos, giving raw consumer voice and creator scripts in one go.
- **Public why:** The standard tool for saving online videos with comments and transcripts for research.
- **Jobs:** collect consumer voice, study a brand or market
- **Use when:** need transcripts of review videos, collecting YouTube comments at scale, archiving a brand's ads
- **Pairs with:** egbertbouman/youtube-comment-downloader, HumanSignal/label-studio
- **First try:** Ask Claude Code to install yt-dlp and run `yt-dlp --skip-download --write-auto-subs --write-comments --write-info-json <video URL>`, then summarise the comments file.

## b. Public datasets

### [alltheplaces/alltheplaces](https://github.com/alltheplaces/alltheplaces) · evergreen · install once · status: new
- **What:** A project that collects store and branch locations from thousands of brands' store-finder pages and publishes them as free downloadable map data.
- **Why for you:** Shows where chains have stores, a starting point for store-location or white-space ideas (check which Indian chains are covered first).
- **Public why:** Free, regularly refreshed store locations for thousands of brands, without scraping anything yourself.
- **Jobs:** find data, study a brand or market
- **Use when:** mapping a competitor's stores, looking for gaps in store coverage, building a store-finder style app
- **Pairs with:** dr5hn/countries-states-cities-database, yashveeeeeeer/india-geodata
- **First try:** Open alltheplaces.xyz, find the latest output, and search the brand list for one chain you care about. (https://alltheplaces.xyz)

### [awesomedata/awesome-public-datasets](https://github.com/awesomedata/awesome-public-datasets) · evergreen · click and use · status: new
- **What:** A large, topic-sorted list of free public datasets (economics, agriculture, government, social sciences and more), with a status mark showing which links still work.
- **Why for you:** The first place to look when a Daily Reader item or a category question needs a public number you don't already have; it even lists a few India price and packaged-food datasets.
- **Public why:** One browsable page that points to most well-known free datasets, sorted by topic, so you don't start a data hunt from a blank search box.
- **Jobs:** find data
- **Use when:** starting a data hunt on a new topic, need a public source for a number, browsing for app or story ideas
- **Pairs with:** rfordatascience/tidytuesday, the-pudding/data
- **First try:** Open the README, jump to the Economics and Agriculture sections, and open three dataset links marked OK. (https://github.com/awesomedata/awesome-public-datasets)

### [dgunning/edgartools](https://github.com/dgunning/edgartools) · evergreen · install once · status: new
- **What:** Pulls US company filings from the SEC into clean income statements, balance sheets and text, with a built-in Claude connector.
- **Why for you:** Ask Claude for P&G, Unilever ADR or Colgate segment numbers straight from filings when benchmarking Indian FMCG peers.
- **Public why:** The easiest free way to get official US company financials into Claude, no API key needed.
- **Jobs:** study a brand or market, find data, extend Claude
- **Use when:** global peer benchmarking, reading 10-K sections fast, need exact reported numbers
- **Pairs with:** JerBouma/FinanceDatabase
- **First try:** Ask Claude Code to pip install "edgartools[ai]" and add the edgartools-mcp server, then ask for Colgate's last 3 years of revenue.

### [dr5hn/countries-states-cities-database](https://github.com/dr5hn/countries-states-cities-database) · evergreen · click and use · status: new
- **What:** A clean reference list of 250 countries, their states, about 170,000 cities and many postcodes, in CSV and many other formats, with a web export tool.
- **Why for you:** Drop-in city and state lists for any Musings app that needs a location picker or a 'where are you from' screen.
- **Public why:** A ready, maintained list of countries, states and cities you can download as CSV for forms, maps and apps.
- **Jobs:** find data, build an app faster
- **Use when:** need a city or state dropdown, cleaning messy location data, matching cities to states
- **Pairs with:** alltheplaces/alltheplaces
- **First try:** Download the CSV for cities and filter to India in Excel to see states and cities listed. (https://github.com/dr5hn/countries-states-cities-database)

### [drpakhare/NFHS-6](https://github.com/drpakhare/NFHS-6) · evergreen · click and use · status: new
- **What:** India's National Family Health Survey indicators from round 3 (2005-06) to round 6 (2023-24), lined up for every state, urban and rural, in one Excel file plus a browser dashboard.
- **Why for you:** Household facts behind FMCG demand (clean cooking fuel, sanitation, women's schooling, obesity, phone ownership) by state and over 20 years, in one Excel workbook.
- **Public why:** The newest Indian household health survey, tidied into one Excel workbook and a click-around dashboard, so you can compare states and see change over time.
- **Jobs:** find data, study a brand or market
- **Use when:** comparing states for a launch, need a household trend over 20 years, building a chart about Indian homes
- **Pairs with:** nso-india/esankhyiki-mcp
- **First try:** Open the dashboard, pick one indicator (e.g. clean cooking fuel) and compare urban vs rural for your home state across rounds. (https://drpakhare.github.io/NFHS-6/dashboard/)
- **Notes:** Only 2 stars and not endorsed by IIPS, but the only clean NFHS 3-6 state workbook found. Check numbers against the official report.

### [Ghongha007/india-osint](https://github.com/Ghongha007/india-osint) · new · click and use · status: new
- **What:** 179 Indian public-data sources (companies, government, courts, spending, land, environment), each with access type (open, login, captcha, paid), who runs it, and the date it was last checked.
- **Why for you:** A checked map of Indian public data. It says up front which portals actually work and what stands in the way. Low stars, but an unusually exact fit.
- **Public why:** A checked list of Indian public-data portals that tells you up front which ones actually open and what's in the way.
- **Jobs:** find data, study a brand or market
- **Use when:** looking for India public data, company or category research in India, finding a government data source
- **Pairs with:** toddrjones/datasets
- **First try:** Skim the company and public-spending tables and bookmark the Open ones.

### [googletrends/data](https://github.com/googletrends/data) · evergreen · click and use · status: new
- **What:** Google's own published datasets behind Google Trends charts and stories, mostly CSV and Excel files of what people searched.
- **Why for you:** Ready-made search-interest files to borrow for Daily Reader angles or to see how Google packages search data into stories.
- **Public why:** Free files from the Google Trends team showing what people searched around events and topics, no scraping needed.
- **Jobs:** find data, study a brand or market
- **Use when:** need search-interest data for a story, looking for chart ideas from search behaviour
- **Pairs with:** the-pudding/data
- **First try:** Open the repo file list, open two recent CSV files and see what topics and countries they cover. (https://github.com/googletrends/data)
- **Notes:** Google's own curated trends data; last updated Oct 2025.

### [hyp1231/AmazonReviews2023](https://github.com/hyp1231/AmazonReviews2023) · evergreen · install once · status: new
- **What:** The UC San Diego Amazon Reviews 2023 dataset: hundreds of millions of product reviews and product details across categories like beauty, grocery and health.
- **Why for you:** Real consumer complaints and praise by category (beauty, personal care, grocery) to mine for product tensions alongside your Reddit and YouTube sources.
- **Public why:** The best-known open collection of shopper reviews, split by category, for finding what buyers love and hate about a product type.
- **Jobs:** collect consumer voice, find data
- **Use when:** mining complaints in a category, testing a product idea against real reviews, need review text at scale
- **Pairs with:** openfoodfacts/open-prices
- **First try:** Open the project site, pick the All Beauty category and download its small review file, then ask Claude to group the top complaints. (https://amazon-reviews-2023.github.io/)
- **Notes:** Finished dataset (2023); not updated, still the reference.

### [JerBouma/FinanceDatabase](https://github.com/JerBouma/FinanceDatabase) · evergreen · install once · status: new
- **What:** A free database of about 300,000 stocks, ETFs and indices worldwide, sorted by country, sector and industry, including Indian NSE stocks.
- **Why for you:** Build a clean list of every listed Indian personal-care or food company by industry before pulling their financials.
- **Public why:** A ready classification of listed companies worldwide, handy for building peer sets.
- **Jobs:** find data, study a brand or market
- **Use when:** building a peer list by sector, finding tickers for a category, country-level company counts
- **Pairs with:** dgunning/edgartools
- **First try:** Ask Claude Code to install financedatabase and export all Indian equities in 'Household & Personal Products' to a CSV.

### [nodef/ifct2017](https://github.com/nodef/ifct2017) · evergreen · install once · status: new
- **What:** The Indian Food Composition Tables 2017 (National Institute of Nutrition): nutrient values for 542 common Indian foods, packaged so Claude Code can export CSV.
- **Why for you:** Indian-specific nutrition numbers (protein, fibre, micronutrients) for checking food or nutrition product claims beyond Open Food Facts.
- **Public why:** Official nutrient values for everyday Indian foods, useful for food apps, diet tools or checking health claims.
- **Jobs:** find data
- **Use when:** checking protein or nutrient claims, building a food or diet app for India
- **Pairs with:** openfoodfacts/open-prices
- **First try:** Ask Claude Code to install the ifct2017 package and export the compositions table to a CSV, then open it in Excel. (https://github.com/ifct2017/compositions)

### [nso-india/esankhyiki-mcp](https://github.com/nso-india/esankhyiki-mcp) · evergreen · install once · status: new
- **What:** India's official statistics office (MoSPI) connector that lets Claude look up official data such as CPI and WPI inflation, household spending (HCES), jobs (PLFS), NFHS and NSS survey rounds.
- **Why for you:** Lets Claude Code pull official India CPI, household consumption and labour numbers straight into an FMCG or category question, instead of hunting PDFs on the MoSPI site.
- **Public why:** Ask an AI assistant for official Indian government statistics in plain language and get the actual numbers back, with no API key or coding.
- **Jobs:** find data, study a brand or market
- **Use when:** need official India inflation or household spending figures, sizing a category by state or rural/urban, checking a claim against government data
- **Pairs with:** drpakhare/NFHS-6, yashveeeeeeer/india-geodata
- **First try:** Run `claude mcp add esankhyiki-mcp --transport http https://mcp.mospi.gov.in/`, then ask Claude for the latest CPI food inflation for rural vs urban India. (https://mcp.mospi.gov.in/)

### [rfordatascience/tidytuesday](https://github.com/rfordatascience/tidytuesday) · evergreen · click and use · status: new
- **What:** A new real-world dataset every Monday, each with a short description and direct file downloads, covering food, retail, culture, games and more.
- **Why for you:** A weekly stream of quirky, clean datasets that can seed a game, quiz or chart idea for Musings projects.
- **Public why:** A steady supply of tidy, interesting datasets with notes, ideal for practising charts or finding a hook for an app.
- **Jobs:** find data, make slides and visuals
- **Use when:** looking for a fun dataset, need practice data for a chart, hunting app or game ideas
- **Pairs with:** awesomedata/awesome-public-datasets, the-pudding/data
- **First try:** Open the README's dataset table, pick a 2026 week that sounds consumer-related and download its CSV. (https://github.com/rfordatascience/tidytuesday)

### [the-pudding/data](https://github.com/the-pudding/data) · evergreen · click and use · status: new
- **What:** An index of the datasets behind The Pudding's visual stories on music, culture, books and everyday life, with links to CSV and JSON files.
- **Why for you:** Music and culture data (e.g. vocal range, lyrics) for anasasis song-flow research, plus examples of how data becomes a story.
- **Public why:** Datasets behind well-loved visual stories, so you can reuse the data or learn how a chart-driven story is built.
- **Jobs:** find data, make slides and visuals
- **Use when:** need culture or music data, want a visual story to learn from
- **Pairs with:** rfordatascience/tidytuesday
- **First try:** Open the README table, filter mentally by music keywords, and download one story's CSV. (https://github.com/the-pudding/data)

### [TheEconomist/big-mac-data](https://github.com/TheEconomist/big-mac-data) · evergreen · click and use · status: new
- **What:** The Economist's Big Mac index: the price of a Big Mac in dozens of countries over time, as CSV or Excel, used to compare what money buys across countries.
- **Why for you:** An easy, credible way to explain price and purchasing-power gaps between India and other markets in a deck or post.
- **Public why:** A famous, simple price comparison across countries, downloadable as Excel, good for explaining currency and affordability.
- **Jobs:** find data, make slides and visuals
- **Use when:** explaining affordability across countries, need a simple global price chart, comparing India with other markets
- **Pairs with:** openfoodfacts/open-prices
- **First try:** Download the latest release's Excel file and chart India's dollar price against the US over the last ten years. (https://github.com/TheEconomist/big-mac-data/releases/latest)

### [toddrjones/datasets](https://github.com/toddrjones/datasets) · new · click and use · status: new
- **What:** 150+ free datasets for social science and economics, grouped by theme: time use, household surveys, cost of living, working, businesses, demography, multi-country.
- **Why for you:** The time-use, household-survey and cost-of-living sections are a shortcut to how people actually spend time and money.
- **Public why:** One page of free, trustworthy datasets on how people spend time and money, so your idea starts from numbers, not guesses.
- **Jobs:** find data
- **Use when:** looking for consumer behaviour data, needing a household or time-use dataset, grounding an app idea in numbers
- **Pairs with:** Ghongha007/india-osint
- **First try:** Open the Time Use and Multi-country sections and note which ones include India. (https://www.toddrjones.com/datasets/)

### [yashveeeeeeer/india-geodata](https://github.com/yashveeeeeeer/india-geodata) · evergreen · click and use · status: new
- **What:** A browsable catalog of India geographic data: boundaries down to villages and postal areas, census and election data, night-time lights by district, roads, health and school facilities.
- **Why for you:** Night-time lights and census layers by district are a quick proxy for spending power when thinking about where a product or store makes sense.
- **Public why:** One catalog site that gathers scattered India map and place data, with small web tools, so you don't dig through government portals.
- **Jobs:** find data, study a brand or market
- **Use when:** need postal-area or village boundaries, looking for a district wealth proxy, planning store locations in India
- **Pairs with:** alltheplaces/alltheplaces
- **First try:** Open the catalog site, try the Nighttime Lights tool and compare two districts you know. (https://yashveeeeeeer.github.io/india-geodata/)

### [yihui-dev/how-profitable-startups-grow](https://github.com/yihui-dev/how-profitable-startups-grow) · new · click and use · status: new
- **What:** A weekly-updated table of 800+ small startups with their revenue band, 30-day growth trend, category and how each one gets customers.
- **Why for you:** Startup financials are a lane-b focus: before building a musing into something real, check which small products in that category actually make money and how they found users.
- **Public why:** A reality check for side-project ideas: see which small products in a category earn real revenue and which acquisition route got them there.
- **Jobs:** find data, study a brand or market
- **Use when:** I want to know if a product idea can make money, I want to see how small startups find customers, I want examples of profitable niche apps
- **First try:** Open the README, jump to the category closest to your next idea, and note the top three by revenue and their growth route. (https://github.com/yihui-dev/how-profitable-startups-grow#by-category)

## c. Design themes

### [allweonedev/presentation-ai](https://github.com/allweonedev/presentation-ai) · evergreen · click and use · status: new
- **What:** An open-source Gamma-style tool that writes an outline and builds themed slides from a topic.
- **Why for you:** Useful to compare against presenton for look and layout when you want card-style, modern-looking decks for brand or idea pitches.
- **Public why:** A free, open alternative to Gamma for AI-built slides with themes you can customise.
- **Jobs:** make slides and visuals, try AI apps
- **Use when:** Gamma-style visual deck from a topic, want to compare AI deck looks
- **Pairs with:** presenton/presenton
- **First try:** Open the live demo, type a topic such as a protein snack launch, and review the outline and theme it picks. (http://presentation.allweone.com)

### [anthropics/skills](https://github.com/anthropics/skills) · evergreen · install once · status: new
- **What:** Official Claude skills, including pptx (make and edit PowerPoint), theme-factory (apply a consistent theme), frontend-design (avoid generic AI-looking pages) and canvas-design.
- **Why for you:** Installs straight into Claude Code, so decks and musing front-ends get a deliberate look instead of the default AI style.
- **Public why:** Drop-in instructions that make Claude produce real PowerPoint files and less generic-looking designs.
- **Jobs:** make slides and visuals, make it look good
- **Use when:** Claude needs to build a .pptx, app looks like every other AI app, want one theme across a deck
- **Pairs with:** Leonxlnx/taste-skill, presenton/presenton
- **First try:** In Claude Code run /plugin marketplace add anthropics/skills, install example-skills, then ask for a page using the frontend-design skill. (https://github.com/anthropics/skills)

### [antvis/Infographic](https://github.com/antvis/Infographic) · evergreen · needs setup · status: new
- **What:** Generates infographics (timelines, lists, comparisons, processes) from short text descriptions, built to work with AI tools.
- **Why for you:** Claude can write the short description and you get a designed infographic for decks or Substack visuals instead of plain bullet slides.
- **Public why:** Turns plain text into designed infographics, so slides carry more than bullet points.
- **Jobs:** make slides and visuals
- **Use when:** process or timeline slide, turn bullets into a visual, AI-made infographic
- **Pairs with:** anthropics/skills, rawgraphs/rawgraphs-app
- **First try:** Open the gallery on the site, pick a timeline template, and ask Claude to write its text for a brand history. (https://infographic.antv.vision)

### [arla6ka/design.how](https://github.com/arla6ka/design.how) · new · install once · status: new
- **What:** A set of design skills for AI builders: build a design system for an app, move screens onto it, review a screen against design rules, and make your own logo, font or motion clip. Ships a few ready-made looks too.
- **Why for you:** daily-reader is growing page by page (by day, by theme, search); the ui-review skill checks each new page against one set of rules so the site stays one look as it grows.
- **Public why:** Stops an app built screen by screen with AI from drifting into five slightly different looks, and reviews any screen against plain design rules.
- **Jobs:** make it look good, build an app faster
- **Use when:** my app's pages don't look like they belong together, I want a screen reviewed for design problems, I want my own logo or font
- **First try:** Install the skills with one npx line, open your app's folder and ask ui-review to review the home page. (https://design.how)

### [AstroDraw/AstroChart](https://github.com/AstroDraw/AstroChart) · evergreen · install once · status: new
- **What:** A drawing library that turns planet positions into a clean astrology wheel picture on a web page.
- **Why for you:** Pairs with an MIT astronomy engine to show a horoscope wheel without AGPL code.
- **Public why:** Draws the familiar astrology chart wheel in your web app from positions you already have; it does no calculations itself.
- **Jobs:** make it look good, build an app faster
- **Use when:** showing a horoscope wheel, my astrology app looks plain
- **Pairs with:** cosinekitty/astronomy, g-battaglia/kerykeion
- **First try:** Add the library to a test page and draw the sample chart from its README data. (https://astrodraw.github.io/)

### [bradtraversy/design-resources-for-developers](https://github.com/bradtraversy/design-resources-for-developers) · evergreen · click and use · status: new
- **What:** A big curated list of free design resources: illustrations, icons, fonts, colour tools, stock photos, templates and inspiration sites.
- **Why for you:** One place to find illustrations, stock images and inspiration galleries for decks and musings when a picked tool falls short.
- **Public why:** A reference list of free design assets and tools, sorted by type.
- **Jobs:** make it look good, make slides and visuals
- **Use when:** need free illustrations or stock photos, looking for design inspiration
- **Pairs with:** skyzhao1223/free-for-creators
- **First try:** Open the Illustrations and Inspiration sections and bookmark three sources for your next deck. (https://github.com/bradtraversy/design-resources-for-developers)

### [codewithsadee/vcard-personal-portfolio](https://github.com/codewithsadee/vcard-personal-portfolio) · evergreen · click and use · status: new
- **What:** A single-page personal portfolio in plain HTML and CSS with about, resume, portfolio and contact sections.
- **Why for you:** A simple copy-and-edit portfolio page for showcasing builds.
- **Public why:** The quickest way to get a good-looking personal portfolio: edit the text and images, then host it free.
- **Jobs:** make it look good
- **Use when:** I want a portfolio site, online resume, show my projects
- **Pairs with:** arthelokyo/astrowind
- **First try:** Open the live demo, download the repo, and replace the name, photo and project cards with your own. (https://codewithsadee.github.io/vcard-personal-portfolio/)

### [deeplethe/solid-glass](https://github.com/deeplethe/solid-glass) · new · install once · status: new
- **What:** A ready-made visual style (a single stylesheet) with a soft, solid-glass look for apps built on the popular shadcn/ui components, light and dark.
- **Why for you:** A distinct look for AI-style tools like claude-coach.
- **Public why:** Gives an AI or chat app a premium, tactile look in one step if it already uses shadcn/ui components.
- **Jobs:** make it look good
- **Use when:** my AI app looks plain, want a glass look that stays readable, app uses shadcn/ui
- **Pairs with:** heydamir/unslop
- **First try:** Open the blocks gallery on the demo site and pick the screen closest to your app. (https://deeplethe.github.io/solid-glass)
- **Notes:** Works only in apps built with shadcn/ui.

### [dicebear/dicebear](https://github.com/dicebear/dicebear) · evergreen · click and use · status: new
- **What:** Makes avatars from a name or word in about 70 styles, including hand-drawn people, pixel art and cartoon faces.
- **Why for you:** Instant faces for frontrow's comedy personas or notice-period's office characters, consistent per name.
- **Public why:** Free, varied avatars for characters, users or personas without hiring an illustrator.
- **Jobs:** make it look good, make games
- **Use when:** characters or personas need faces, placeholder user avatars, pixel-art characters
- **Pairs with:** phosphor-icons/homepage
- **First try:** Open the playground, try the hand-drawn and pixel styles with five persona names, and download SVGs. Check each style's licence. (https://www.dicebear.com/playground)

### [diego3g/craft](https://github.com/diego3g/craft) · new · install once · status: new
- **What:** Design skills that make an AI assistant work like a careful designer: write a short brief, list every state a screen can be in, reuse your design system, and check its own work.
- **Why for you:** The Daily Reader site and every musing need screens that hold up in empty, loading and error states; craft writes the design brief once and keeps later screens consistent.
- **Public why:** Stops AI-built screens from looking unfinished: every page gets a design brief, all its states, and a consistent look.
- **Jobs:** make it look good, build an app faster, extend Claude
- **Use when:** my AI-built app looks inconsistent, I want screens with empty and error states handled, I want a design brief before building
- **Pairs with:** mocasus/unprompted
- **First try:** Install the plugin in Claude, run the setup command on your current project and read the design brief it writes. (https://github.com/diego3g/craft#install)

### [ellisonleao/magictools](https://github.com/ellisonleao/magictools) · evergreen · click and use · status: new
- **What:** A long-running curated list of game development resources: free art, sound, fonts, tools and tutorials.
- **Why for you:** One place to find free sprites, sound effects and game-feel tutorials for the games you build.
- **Public why:** Find free art, music, sound effects and tips that make a hobby game feel polished instead of placeholder.
- **Jobs:** make games, make it look good
- **Use when:** my game needs art and sound, free game assets, make my game feel better
- **Pairs with:** 4ian/GDevelop, game-icons/icons
- **First try:** Open the README, go to the Graphics and Audio sections, and pick one free asset pack for your game.

### [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) · evergreen · click and use · status: new
- **What:** A free whiteboard where every shape and diagram looks hand-drawn.
- **Why for you:** Hand-drawn frameworks and flows make decks and Substack posts look human, not template-made, and it suits last-bencher's notebook feel.
- **Public why:** The quickest way to make sketchy, friendly diagrams that drop into any deck.
- **Jobs:** make slides and visuals, make it look good
- **Use when:** framework or flow slide, want a human, sketchy look, quick wireframe of an app screen
- **Pairs with:** jgraph/drawio-desktop
- **First try:** Open excalidraw.com, draw a 2x2 framework, and export it as PNG with a transparent background into a slide. (https://excalidraw.com)

### [game-icons/icons](https://github.com/game-icons/icons) · evergreen · click and use · status: new
- **What:** Thousands of game-style icons (items, weapons, characters, objects) you can recolour and download.
- **Why for you:** Ready item and badge icons for last-bencher power-ups and achievements without drawing anything.
- **Public why:** A huge free icon library made for games, with an in-browser recolour tool.
- **Jobs:** make games, make it look good
- **Use when:** game items or badges, achievement icons, bold symbolic icons
- **Pairs with:** nostalgic-css/NES.css, Orama-Interactive/Pixelorama
- **First try:** Search game-icons.net for school items, recolour one to your palette, and download as SVG. Credit the author (CC-BY). (https://game-icons.net)

### [heydamir/unslop](https://github.com/heydamir/unslop) · new · install once · status: new
- **What:** A design add-on for AI builders that finds what makes an app look AI-made (purple gradients, glows, emoji labels, uneven spacing) and redesigns the screen pass by pass.
- **Why for you:** Quick polish pass for any musings game or tool before it goes public.
- **Public why:** If your app looks like every other vibecoded app, this gives it a designed look with its own character without you learning design.
- **Jobs:** make it look good, extend Claude
- **Use when:** my app looks generic or AI-made, before showing the app to friends, landing page feels cheap
- **Pairs with:** Leonxlnx/taste-skill, oil-oil/oil-ui
- **First try:** Install the plugin, open your project and ask it to unslop your main screen; review the before/after.

### [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) · evergreen · install once · status: new
- **What:** An AI skill that turns any document into a native, editable PowerPoint: real slide masters, native shapes and data-backed charts and tables, not flat text boxes or a filled-in template.
- **Why for you:** Slide themes are your lane-c priority and ppt-master came top in a 32-deck head-to-head for 'a PPTX a colleague will edit': the format brand-team decks have to be in.
- **Public why:** Makes decks other people can actually edit in PowerPoint, with real charts and masters, straight from a report or notes.
- **Jobs:** make slides and visuals
- **Use when:** I need a PowerPoint my team will edit, I want to turn a report or notes into a deck, I need real charts in slides, not pictures of charts
- **Pairs with:** op7418/guizang-ppt-skill
- **First try:** Install it as a skill and feed it a two-page note; open the PPTX and check that the charts are editable. (https://hugohe3.github.io/ppt-master-examples/)

### [hyhy111/game-assets-maker](https://github.com/hyhy111/game-assets-maker) · new · click and use · status: new
- **What:** A free Windows and Mac desktop app that turns a short video into transparent PNG animation frames for games: it pulls frames, removes the background, aligns and trims them, and keeps each character's idle, walk and jump moves organised.
- **Why for you:** For last-bencher you could film yourself throwing a chalk or ducking a duster on a plain wall and get a game-ready animation in three steps, no drawing skills needed.
- **Public why:** Turns any short clip on a plain background into game animation frames, locally and free, so you can act out a move instead of drawing it.
- **Jobs:** make games
- **Use when:** I want a character animation but can't draw, I have a video clip I want to use as a game sprite, I need transparent frames for a 2D game
- **Pairs with:** skulitom/Pixelbolt
- **First try:** Install the Windows build, film a 3-second move against a plain wall on your phone, import it and export the transparent frames. (https://github.com/hyhy111/game-assets-maker/releases/latest)

### [jdan/98.css](https://github.com/jdan/98.css) · evergreen · click and use · status: new
- **What:** One stylesheet that makes any web page look like Windows 98: buttons, windows, menus, title bars.
- **Why for you:** Instant nostalgic character with one line, the opposite of the AI look. Good for retro or school-era themes.
- **Public why:** Give any web page an instant Windows 98 look with one line: nostalgic and nothing like AI-made design.
- **Jobs:** make it look good, make games
- **Use when:** retro or nostalgic theme, building a game or toy app, quick prototype with personality
- **Pairs with:** patch-gg/pixelfx, mocasus/unprompted
- **First try:** Open the demo page and imagine one of your musings dressed in it. (https://jdan.github.io/98.css)

### [jgraph/drawio-desktop](https://github.com/jgraph/drawio-desktop) · evergreen · install once · status: new
- **What:** The draw.io diagram editor as an offline desktop app for flowcharts, org charts and process maps.
- **Why for you:** For clean, exact diagrams (value chains, route-to-market, app flows) that work offline on a locked-down office laptop.
- **Public why:** Free, offline, full-featured diagram tool with large shape libraries.
- **Jobs:** make slides and visuals
- **Use when:** precise flowchart or process map, offline diagramming, org or value-chain chart
- **Pairs with:** excalidraw/excalidraw, mermaid-js/mermaid-live-editor
- **First try:** Install from Releases, open a flowchart template, and export a route-to-market diagram as SVG. (https://github.com/jgraph/drawio-desktop/releases)

### [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) · new · install once · status: new
- **What:** A logo-design add-on for AI builders that takes you from a short brief to tested logo concepts, a final SVG logo and a full favicon and app-icon set.
- **Why for you:** Gives each musings app a proper logo and icon set instead of an emoji.
- **Public why:** Your app gets a real logo, favicon and app icons that look right at every size, without hiring a designer.
- **Jobs:** make it look good, make it production-ready, extend Claude
- **Use when:** my app has no logo, need a favicon and app icon, making the app look official
- **Pairs with:** kubai087/kubai-icons
- **First try:** Install the skill, describe your app in two lines and ask for three logo concepts; pick one and ask for the favicon set.

### [kubai087/kubai-icons](https://github.com/kubai087/kubai-icons) · new · click and use · status: new
- **What:** 5,300+ free animated icons in one consistent style, with a website to search, recolour and download them, plus an add-on that draws new icons in the same style.
- **Why for you:** Consistent icon set for game menus and tool dashboards.
- **Public why:** Swaps mismatched or emoji icons for one matching set, which makes an app look finished.
- **Jobs:** make it look good
- **Use when:** icons don't match, using emoji as icons, need an icon that doesn't exist
- **Pairs with:** kaankiziltug/logo-design-skill, lucide-icons/lucide
- **First try:** Search icons.kubai.design for the five icons your app's menu needs and download them as SVG. (https://icons.kubai.design)

### [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · evergreen · install once · status: new
- **What:** A Claude skill with design rules that steer AI-built pages away from the generic 'AI look'.
- **Why for you:** Pairs with Anthropic's frontend-design skill so musings stop looking like every other Claude-made app.
- **Public why:** Plain rules an AI follows to make interfaces that look designed, not generated.
- **Jobs:** make it look good, build an app faster
- **Use when:** app looks generic, want bolder layout and type, before showing a build to others
- **Pairs with:** anthropics/skills
- **First try:** Install it with the README's one-line command, then ask Claude to redesign one existing musing page and compare. (https://github.com/Leonxlnx/taste-skill)

### [lucas-martinic/polyfork-catalog](https://github.com/lucas-martinic/polyfork-catalog) · new · click and use · status: new
- **What:** 3,850 free low-poly 3D models and 40 themed kits for web games and 3D scenes, as GLB files or as code you can tweak (colour, season, parts).
- **Why for you:** Ready 3D props for a game like last-bencher if it goes 3D.
- **Public why:** Fills an empty 3D game or scene with matching free models in minutes, usable in commercial projects.
- **Jobs:** make games, make it look good
- **Use when:** my 3D game looks empty, need matching props, building a three.js scene
- **Pairs with:** game-icons/icons, Sunghwan0112/spritecast
- **First try:** Browse the kits on polyfork.dev and pick one that matches your game's theme. (https://polyfork.dev/assets)

### [lucide-icons/lucide](https://github.com/lucide-icons/lucide) · evergreen · click and use · status: new
- **What:** Over 1,600 clean, line-style icons, searchable and downloadable as SVG or PNG.
- **Why for you:** The default icon set Claude Code reaches for in apps, so knowing the site helps you pick and swap icons by name.
- **Public why:** The most widely used open icon set for apps, easy to browse and download.
- **Jobs:** make it look good, build an app faster
- **Use when:** app icons by name, simple line icons for slides
- **Pairs with:** phosphor-icons/homepage
- **First try:** Browse lucide.dev, pick icons for an app's nav bar, and give Claude their names to use. (https://lucide.dev)

### [markmap/markmap](https://github.com/markmap/markmap) · evergreen · click and use · status: new
- **What:** Turns an indented text outline into an interactive mind map.
- **Why for you:** Turns a reading's pointers or an idea list into a mind map for a deck or a planning page in seconds.
- **Public why:** Paste an outline, get a clean mind map to show or share.
- **Jobs:** make slides and visuals
- **Use when:** show structure of an idea, mind map from notes, overview slide
- **Pairs with:** mermaid-js/mermaid-live-editor
- **First try:** Paste a reading's headings and bullets into the online editor and download the map as an image. (https://markmap.js.org/repl)

### [marp-team/marp](https://github.com/marp-team/marp) · evergreen · install once · status: new
- **What:** Write slides as a simple text file and convert them to PDF, PPTX or images, with themes.
- **Why for you:** Claude Code can write a whole deck as one text file and convert it in one step, which suits quick reading-based or digest-style decks.
- **Public why:** Lets you or an AI write a deck as plain text and get clean, consistent slides out.
- **Jobs:** make slides and visuals
- **Use when:** text-heavy decks fast, want Claude to write and render slides in one go
- **Pairs with:** anthropics/skills, mermaid-js/mermaid-live-editor
- **First try:** Ask Claude Code to install Marp CLI and convert a 5-slide Markdown file to PDF and PPTX. (https://marp.app)
- **Notes:** Works best when Claude Code runs Marp for you; the web version is inactive.

### [meodai/farbvelo](https://github.com/meodai/farbvelo) · evergreen · click and use · status: new
- **What:** A playful random colour-palette generator that makes harmonious palettes you can tweak and copy.
- **Why for you:** Quick way to find a palette with character for a deck theme or a game, instead of default blues.
- **Public why:** Free palette generator that gives you fresh colour sets in one click.
- **Jobs:** make it look good, make slides and visuals
- **Use when:** need a colour theme, deck or app looks bland, pick a game palette
- **Pairs with:** anthropics/skills, penpot/penpot
- **First try:** Open the site, cycle palettes until one fits, and copy the colour codes into Claude's theme prompt. (https://farbvelo.elastiq.ch)

### [mermaid-js/mermaid-live-editor](https://github.com/mermaid-js/mermaid-live-editor) · evergreen · click and use · status: new
- **What:** Type a short text description and instantly see it drawn as a flowchart, timeline, mind map or chart.
- **Why for you:** Claude can write the text for any flow (a user journey, the digest pipeline) and you paste it in to get a diagram in seconds.
- **Public why:** The easiest way to turn AI-written text into a diagram you can export.
- **Jobs:** make slides and visuals
- **Use when:** AI wrote the flow, need the picture, timeline or journey slide, quick diagram without drawing
- **Pairs with:** jgraph/drawio-desktop, marp-team/marp
- **First try:** Ask Claude for a Mermaid flowchart of an app's sign-up flow, paste it into mermaid.live and export as PNG. (https://mermaid.live)

### [mocasus/unprompted](https://github.com/mocasus/unprompted) · new · install once · status: new
- **What:** A design protocol for AI coding agents: pick a visual direction, build against six design contracts, then run 67 checks that catch the generic AI look (gradients, blur orbs, identical cards).
- **Why for you:** Your rule for musings is 'never AI-ish'. This turns that rule into checks Claude has to pass.
- **Public why:** If you build with AI, this stops your app from looking like every other AI-made app.
- **Jobs:** make it look good, build an app faster
- **Use when:** starting a new app's design, a build looks generic or AI-made, picking a visual direction
- **Pairs with:** skyzhao1223/free-for-creators, jdan/98.css
- **First try:** Open the Live Studio, compare the archetypes, then add it as a skill on your next musing build. (https://mocasus.github.io/unprompted/)

### [nostalgic-css/NES.css](https://github.com/nostalgic-css/NES.css) · evergreen · click and use · status: new
- **What:** A copy-in stylesheet that makes buttons, boxes and dialogs look like an 8-bit Nintendo game.
- **Why for you:** An instant retro game look for last-bencher menus and score screens with no design work.
- **Public why:** Gives any small web app or game a full pixel-art look by adding one stylesheet.
- **Jobs:** make it look good, make games
- **Use when:** retro game UI, playful app with character, pixel-art menus
- **Pairs with:** jdan/98.css, Orama-Interactive/Pixelorama
- **First try:** Ask Claude Code to add NES.css to a page and restyle the start screen with its dialog and button classes. (https://nostalgic-css.github.io/NES.css/)
- **Notes:** Not updated since 2024; finished and still the reference pixel look.

### [oil-oil/oil-slide](https://github.com/oil-oil/oil-slide) · new · install once · status: new
- **What:** A slide skill that first paints the whole deck as a design in a named art style, lets you approve the direction, then rebuilds each slide as editable HTML and exports PPTX.
- **Why for you:** Slide themes are your lane-c priority: this produces decks with a real illustrated art direction (one character and world across slides), far from the template look.
- **Public why:** Makes decks that look art-directed rather than templated, and still exports editable PowerPoint.
- **Jobs:** make slides and visuals, make it look good
- **Use when:** I want a deck with a distinctive illustrated style, I want vertical image carousels for social, I need editable PPTX at the end
- **First try:** Install the skill and ask for a 5-slide deck on any topic; pick one of the three art directions it offers and export the PPTX. (https://slide.oiloil.org)

### [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) · new · install once · status: new
- **What:** A design add-on for AI builders that mocks up three different visual directions for your app side by side so you can pick one before it builds.
- **Why for you:** Pick a look for a new game or tool before committing to it.
- **Public why:** Lets you choose your app's look from real options instead of accepting the first design your AI makes.
- **Jobs:** make it look good, extend Claude
- **Use when:** starting a new app's look, can't decide on a style, redesigning an old screen
- **Pairs with:** heydamir/unslop
- **First try:** Browse the 141 examples on ui.oiloil.org, then install the skill and ask for a three-direction comparison of your home screen. (https://ui.oiloil.org)

### [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) · evergreen · install once · status: new
- **What:** A slide skill that makes single-file web presentations in two strong looks, magazine-style or Swiss grid, with speaker notes, a rehearsal mode and matching cover images for social posts.
- **Why for you:** For talks you present yourself, its Swiss and magazine looks are the anti-template style you want, and the same theme makes the Substack cover image so a talk and its post match.
- **Public why:** Gives presentations a designed editorial look in one HTML file, with speaker notes and rehearsal built in, for talks you present from a browser.
- **Jobs:** make slides and visuals, make it look good
- **Use when:** I'm presenting from my own laptop and want it to look designed, I want slides and a matching cover image, I want to rehearse with speaker notes and timings
- **Pairs with:** hugohe3/ppt-master
- **First try:** Install with one npx line and ask for a 7-slide Swiss-style deck from any article you've written.

### [Orama-Interactive/Pixelorama](https://github.com/Orama-Interactive/Pixelorama) · evergreen · click and use · status: new
- **What:** A free pixel-art editor with layers and animation that runs in the browser or as a desktop app.
- **Why for you:** Draw or tweak sprites and animations for last-bencher without learning a paid tool.
- **Public why:** Full pixel-art and sprite-animation editor, free, in the browser.
- **Jobs:** make games, make it look good
- **Use when:** make game sprites, animate a small character, edit pixel art
- **Pairs with:** game-icons/icons, nostalgic-css/NES.css
- **First try:** Open the web version, draw a 32x32 desk sprite with a 2-frame animation, and export a sprite sheet PNG. (https://orama-interactive.github.io/Pixelorama/)

### [papercss/papercss](https://github.com/papercss/papercss) · evergreen · click and use · status: new
- **What:** A copy-in stylesheet that makes pages look hand-drawn on paper, with wobbly borders and a handwritten feel.
- **Why for you:** Fits last-bencher's notebook and school-desk mood, and any musing that should feel informal.
- **Public why:** A sketchy, paper-like look for web pages without design skills.
- **Jobs:** make it look good, make games
- **Use when:** notebook or school theme, informal, friendly app, avoid the polished SaaS look
- **Pairs with:** excalidraw/excalidraw
- **First try:** Ask Claude Code to add PaperCSS to a page and compare it side by side with the current look. (https://www.getpapercss.com)

### [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) · new · click and use · status: new
- **What:** 244 pixel-art effects and animations (fire, magic, weather, pickups, UI) you can play live, recolour and export as sprite sheets, plus a Claude skill that makes new ones.
- **Why for you:** Ready-made juice for a browser game: hits, pickups and UI pops that would take days to draw. Fits a game like last-bencher.
- **Public why:** Hundreds of ready pixel-art effects you can recolour and drop into a small game, no drawing skills needed.
- **Jobs:** make games, make it look good
- **Use when:** building a game, adding animations or effects, pixel art look
- **Pairs with:** skyzhao1223/free-for-creators, jdan/98.css
- **First try:** Open the gallery, recolour two effects to your game's palette and export the sprite sheets. (https://patch-gg.github.io/pixelfx/)

### [penpot/penpot](https://github.com/penpot/penpot) · evergreen · click and use · status: new
- **What:** A free, open alternative to Figma for designing screens, prototypes and design systems in the browser.
- **Why for you:** Mock up a musing's key screens or a deck layout before asking Claude to build it.
- **Public why:** Free browser design tool for screens and prototypes without a Figma subscription.
- **Jobs:** make it look good, build an app faster
- **Use when:** mock up screens first, share a design for feedback, build a small style guide
- **Pairs with:** meodai/farbvelo, phosphor-icons/homepage
- **First try:** Sign up on design.penpot.app, open a community template, and sketch one app screen. (https://design.penpot.app)

### [phosphor-icons/homepage](https://github.com/phosphor-icons/homepage) · evergreen · click and use · status: new
- **What:** About 1,250 icons, each in six styles from thin to bold, filled and two-tone.
- **Why for you:** One family that matches across decks and apps; the duotone style gives slides a crafted feel.
- **Public why:** Consistent icons with real stylistic range, free to use anywhere.
- **Jobs:** make it look good, make slides and visuals
- **Use when:** icons for a deck, app needs a consistent icon set, want duotone or bold icons
- **Pairs with:** lucide-icons/lucide
- **First try:** Search the site for five icons for a deck, switch to duotone, and download them as SVG. (https://phosphoricons.com)

### [pipipi-pikachu/PPTist](https://github.com/pipipi-pikachu/PPTist) · evergreen · click and use · status: new
- **What:** A PowerPoint-like slide editor that runs in the browser and exports PPTX and PDF.
- **Why for you:** A no-install way to fix or restyle a deck on any machine, and a good model to borrow from if a musing ever needs an in-app slide editor.
- **Public why:** Free browser slide editor with most PowerPoint basics, no account and no install.
- **Jobs:** make slides and visuals, build an app faster
- **Use when:** quick deck edit away from Office, need a browser slide editor to embed or borrow from
- **Pairs with:** excalidraw/excalidraw, presenton/presenton
- **First try:** Open the demo, change the theme, add a chart slide, and export as PPTX to check it opens in PowerPoint. (https://pipipi-pikachu.github.io/PPTist/)

### [presenton/presenton](https://github.com/presenton/presenton) · evergreen · install once · status: new
- **What:** Turns a prompt or an uploaded document into a slide deck you can edit, and exports it as PowerPoint or PDF.
- **Why for you:** Feed it a reading summary or a category note and get a first-draft FMCG deck in PPTX that you then polish, rather than starting from a blank slide.
- **Public why:** An open, self-hosted alternative to paid AI deck makers that gives you a real, editable PowerPoint file.
- **Jobs:** make slides and visuals, try AI apps
- **Use when:** first draft of a deck from a document, need editable PPTX, not just images, want AI slides without a paid subscription
- **Pairs with:** anthropics/skills, pipipi-pikachu/PPTist
- **First try:** Install the Windows desktop app from the Releases page, add an API key, and generate a 6-slide deck from a one-paragraph brief. (https://presenton.ai)

### [rawgraphs/rawgraphs-app](https://github.com/rawgraphs/rawgraphs-app) · evergreen · click and use · status: new
- **What:** Paste spreadsheet data and get unusual, well-made charts (alluvial, bump, beeswarm, treemaps) as SVG.
- **Why for you:** Gives category share and brand-switching data in FMCG decks a crafted, editorial look instead of default Excel bars.
- **Public why:** Free browser tool for distinctive charts from a spreadsheet, exported as editable vector images.
- **Jobs:** make slides and visuals, make it look good
- **Use when:** share shift or flow chart for a deck, Excel charts look flat, need a chart you can recolour
- **Pairs with:** excalidraw/excalidraw, pipipi-pikachu/PPTist
- **First try:** Open the app, paste a small brand-share table, make a bump chart and export it as SVG into a slide. (https://app.rawgraphs.io)

### [rektdeckard/departure-mono](https://github.com/rektdeckard/departure-mono) · evergreen · click and use · status: new
- **What:** A free pixel-style typewriter font with a lo-fi, technical look.
- **Why for you:** A font with character for game screens, score boards or a Daily Reader header that should not look like default Inter.
- **Public why:** One downloadable font that gives an app or slide an instant retro-tech personality.
- **Jobs:** make it look good, make games
- **Use when:** retro or terminal look, headline font with personality, game UI text
- **Pairs with:** nostalgic-css/NES.css, phosphor-icons/homepage
- **First try:** Download it from the site, install it, and set a deck title slide in it to see the effect. (https://departuremono.com)

### [Seokwoooo/lucian-uxui-prompt](https://github.com/Seokwoooo/lucian-uxui-prompt) · new · click and use · status: new
- **What:** A live gallery of 480 ready UI pieces, from sign-in screens, cookie banners, pricing and FAQ to charts and animations, each copyable as code or as a prompt.
- **Why for you:** Fast source of sign-in, pricing and FAQ blocks for any musings app.
- **Public why:** The boring-but-needed parts of a real app (sign-in, cookie banner, pricing, FAQ, toasts) ready to drop in, with no extra libraries.
- **Jobs:** make it look good, build an app faster
- **Use when:** need a sign-in or pricing page, adding a cookie banner, want a nicer section fast
- **Pairs with:** heydamir/unslop
- **First try:** Open the live gallery, find the cookie banner or sign-in element and copy its prompt. (https://lucianlabs.dev/uxui-prompt/)

### [skulitom/Pixelbolt](https://github.com/skulitom/Pixelbolt) · new · install once · status: new
- **What:** Pixel art and sprite animation an AI assistant can make, check and fix: sprites, tiles, icons and fire, smoke, water or explosion effects from an editable recipe, exported as sprite sheets, GIFs and animated PNGs. Has a browser playground.
- **Why for you:** Gives last-bencher real game art: chalk-dust puffs, a flying paper ball, a ceiling-fan loop, each kept as an editable recipe so Claude can change one frame without redrawing the rest.
- **Public why:** Lets you get small 2D game art and effects from an AI that stays editable, so a fix is one pixel or one frame, not a full redraw.
- **Jobs:** make games, make it look good
- **Use when:** I need sprites or effects for a 2D browser game, I want pixel-art animations as GIFs or sprite sheets, I want to tweak game art by describing the change
- **First try:** Open the browser playground, tweak the explosion generator and download a sprite sheet; then install the skill with one npx line. (https://skulitom.github.io/Pixelbolt/playground/)

### [skyzhao1223/free-for-creators](https://github.com/skyzhao1223/free-for-creators) · new · click and use · status: new
- **What:** 226 free asset sources (music, sound effects, footage, photos, fonts, icons, palettes), each marked for licence, attribution and whether it's safe for monetized use. Links checked weekly.
- **Why for you:** Answers 'can I actually use this in a shipped app?' before you build on an asset. Saves a licence scare later.
- **Public why:** Free fonts, icons, music and sounds, each marked for whether you can use it in something you sell.
- **Jobs:** make it look good, make slides and visuals, make games
- **Use when:** needing fonts, icons, music or sound effects, checking an asset licence, building a game or video
- **Pairs with:** patch-gg/pixelfx, mocasus/unprompted
- **First try:** Filter by 'safe for monetized + no attribution' and save the font and sound-effect sources. (https://skyzhao1223.github.io/free-for-creators/)

### [Sunghwan0112/spritecast](https://github.com/Sunghwan0112/spritecast) · new · needs setup · status: new
- **What:** An add-on for AI builders that turns one character drawing into 2D game sprites that walk, fight and cast in 8 directions, with shadows, ready for common game engines.
- **Why for you:** Animated characters for a 2D game like last-bencher.
- **Public why:** Gives your 2D game proper animated characters from a single picture; paid image steps show their cost first (roughly $0.50 to $3 a character) and there is a free manual route.
- **Jobs:** make games, extend Claude
- **Use when:** my game character doesn't move, need 8-direction walking sprites, want pixel-art characters
- **Pairs with:** HamSanders/soundbox, lucas-martinic/polyfork-catalog
- **First try:** Install the plugin and give it one character image, asking for a walk in 8 directions using the free manual-drawing route.
- **Notes:** Paid image steps cost about $0.50-$3 per character unless you use its free manual route.

## d. Consumer AI apps

### [AienTech/dossier](https://github.com/AienTech/dossier) · new · install once · status: new
- **What:** A private job-search app: one career profile becomes a tailored resume and cover letter for each job, using only your real facts, and every application is tracked from draft to offer.
- **Why for you:** Direct reference for notice-period (find a job in 90 days): see which flows a 5.6k-star job app chose and what you'd do differently.
- **Public why:** A private job-search helper that writes a tailored resume per job using only your real experience.
- **Jobs:** try AI apps
- **Use when:** building a job-search app, job search or resume features, designing a tracker flow
- **First try:** Install the Windows desktop app, add a short profile and run one job posting through it. (https://dossier.aien.me)

### [Anjok07/ultimatevocalremovergui](https://github.com/Anjok07/ultimatevocalremovergui) · evergreen · install once · status: new
- **What:** A desktop app that splits songs into vocals, drums, bass and instruments using AI.
- **Why for you:** Isolate vocals and backing tracks to study how a song moves for anasasis song-flow research.
- **Public why:** The standard free tool for pulling vocals or instruments out of any song.
- **Jobs:** try AI apps
- **Use when:** studying parts of a song, making a karaoke or backing track
- **Pairs with:** chidiwilliams/buzz
- **First try:** Run the Windows installer, load one song, pick a vocal model and export the vocal and instrumental files.

### [chidiwilliams/buzz](https://github.com/chidiwilliams/buzz) · evergreen · install once · status: new
- **What:** A desktop app that transcribes and translates audio and video offline using Whisper.
- **Why for you:** Transcribe stand-up clips for frontrow persona research, or consumer interview recordings, without uploading anything.
- **Public why:** Free, private transcription of any recording on your own computer.
- **Jobs:** collect consumer voice, try AI apps
- **Use when:** turning interviews or videos into text, translating Hindi or Tamil audio
- **Pairs with:** jianchang512/pyvideotrans, Zackriya-Solutions/meetily
- **First try:** Install the Windows build, drop in one audio file, choose a small Whisper model and export the transcript. (https://chidiwilliams.github.io/buzz/)

### [duolicious/duolicious](https://github.com/duolicious/duolicious) · evergreen · needs setup · status: new
- **What:** A complete open-source dating app that matches people on their answers to personality questions instead of photos, with chat, web and mobile apps.
- **Why for you:** A full reference for matching and chat flows if a musing ever touches people-matching.
- **Public why:** A working dating app you can study or run, showing how question-based matching, profiles, chat and moderation fit together. AGPL licence.
- **Jobs:** build an app faster
- **Use when:** building a dating or friend-matching app, matching people by questionnaire, need a reference for chat and profiles
- **Pairs with:** gorse-io/gorse
- **First try:** Try duolicious.app in the browser to see the question-based matching flow, then read the README. (https://duolicious.app)

### [g-battaglia/kerykeion](https://github.com/g-battaglia/kerykeion) · evergreen · install once · status: new
- **What:** A Python astrology engine that works out planet and house positions, aspects and compatibility, and draws natal and synastry chart images.
- **Why for you:** The core engine for any horoscope or compatibility musing, with chart images ready to show.
- **Public why:** Handles the hard astrology maths (birth charts, compatibility between two people, transits) so your app can focus on the experience. AGPL licence: share your code, buy a licence, or use their hosted API.
- **Jobs:** build an app faster, try AI apps
- **Use when:** building a horoscope app, compatibility between two people, drawing a birth chart
- **Pairs with:** AstroDraw/AstroChart, cosinekitty/astronomy
- **First try:** pip install kerykeion, then make a natal chart image for one birth date, time and city. (https://www.kerykeion.net/)
- **Notes:** AGPL-3.0: a public app using it may need to share its code, or buy the commercial licence / use their hosted API.

### [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) · evergreen · install once · status: new
- **What:** A local image-generation studio with a layered canvas for painting, editing and generating images.
- **Why for you:** Make consistent game art for last-bencher (desks, chalkboards, characters) on your own machine without per-image fees.
- **Public why:** A professional-feeling image generator that runs on your own computer, free.
- **Jobs:** make games, make it look good, try AI apps
- **Use when:** making game or app art, editing parts of an image with AI
- **Pairs with:** upscayl/upscayl
- **First try:** Install the Invoke Launcher, pick a starter model, and generate one scene on the canvas. (https://v7.invoke.ai)

### [ItzCrazyKns/Vane](https://github.com/ItzCrazyKns/Vane) · evergreen · needs setup · status: new
- **What:** An open-source Perplexity-style answer engine that searches the web and replies with cited sources (formerly Perplexica).
- **Why for you:** A blueprint for 'answer with citations' if you ever add a sourced Q&A box to the Daily Reader or a musing.
- **Public why:** Shows how a cited AI search product works, and gives you a private one to run.
- **Jobs:** try AI apps, build an app faster
- **Use when:** you want cited web answers privately, borrowing ideas for a search feature
- **Pairs with:** lfnovo/open-notebook
- **First try:** Ask Claude Code to run the one-line Docker command from the README, then open localhost:3000 and ask a question.

### [janhq/jan](https://github.com/janhq/jan) · evergreen · install once · status: new
- **What:** A desktop app that works like ChatGPT but runs open models on your own computer, offline and private.
- **Why for you:** Lets you try the open models you browse on Hugging Face as a chat app before wiring one into frontrow or claude-coach.
- **Public why:** The easiest way to chat with open AI models on your own laptop without sending data anywhere.
- **Jobs:** try AI apps
- **Use when:** testing an open model before building on it, working with private notes offline
- **Pairs with:** Mintplex-Labs/anything-llm, pinokiocomputer/pinokio
- **First try:** Download the Windows installer from jan.ai, open the Hub tab, download a small model and ask it a question. (https://jan.ai)

### [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) · evergreen · install once · status: new
- **What:** A Windows app that transcribes, translates, subtitles and dubs videos into other languages.
- **Why for you:** Subtitle or dub ad films and stand-up clips across Indian languages to compare how a brand or bit lands.
- **Public why:** Adds subtitles and AI dubbing to videos without editing skills.
- **Jobs:** try AI apps, study a brand or market
- **Use when:** subtitling a video, translating an ad into another language
- **Pairs with:** chidiwilliams/buzz
- **First try:** Download the packaged Windows release, unzip to a simple path, run sp.exe and subtitle a one-minute clip. (https://pyvideotrans.com)

### [KKKKhazix/AIHOT](https://github.com/KKKKhazix/AIHOT) · new · needs setup · status: new
- **What:** The engine behind a site that finds hot topics and writes a daily report by itself: collects from sources, scores each item twice, groups duplicate stories, ranks by how many sources talk about it. All selection prompts are public.
- **Why for you:** A working blueprint for exactly this kind of digest (Repo Radar, The Daily Reader). Steal the selection-and-scoring idea even if you never run it. README is mainly in Chinese.
- **Public why:** See how a self-running daily news digest picks and scores stories, and borrow the method for your own topic.
- **Jobs:** build an app faster
- **Use when:** building a digest or news site, designing a selection or scoring step, deduplicating stories
- **First try:** Read docs/selection.md and the prompts folder for the scoring standard; don't install. (https://aihot.news)

### [langgenius/dify](https://github.com/langgenius/dify) · evergreen · click and use · status: new
- **What:** A visual builder for chatbots that answer from your own documents, with a free hosted version and a self-host option.
- **Why for you:** Turn a folder of brand or category notes into a chatbot teammates can query, without writing retrieval code.
- **Public why:** The easiest way to make a 'chat with my documents' bot or a support bot you can embed on your site.
- **Jobs:** try AI apps, build an app faster, use open AI models
- **Use when:** I want a chatbot that answers from my PDFs, add an AI helper to my website, support bot for my app
- **Pairs with:** baptisteArno/typebot.io, Mintplex-Labs/anything-llm
- **First try:** Sign up on Dify Cloud, create a Knowledge base, upload two PDFs, and test a chat app on it. (https://cloud.dify.ai)

### [leemysw/yovoice](https://github.com/leemysw/yovoice) · new · install once · status: new
- **What:** A local AI audio and music studio for Windows and Mac: text to speech, voice cloning, full songs with lyrics, multi-track arranging. Runs on your machine with no cloud fees.
- **Why for you:** Plug-and-play consumer AI and a reference for how a creative AI app is laid out. Relevant to song-flow ideas like anasasis.
- **Public why:** Make voiceovers and short songs on your own laptop, with no per-minute fees.
- **Jobs:** try AI apps, make slides and visuals
- **Use when:** needing voiceover or music, building a creative AI app, song or audio projects
- **Pairs with:** skyzhao1223/free-for-creators
- **First try:** Download the Windows app and turn one paragraph into a voiced clip and a 30-second song. (https://yovoice.leemysw.com)

### [lfnovo/open-notebook](https://github.com/lfnovo/open-notebook) · evergreen · needs setup · status: new
- **What:** An open-source version of Google's NotebookLM: collect sources, ask questions, and generate podcast-style audio.
- **Why for you:** Same idea as your NotebookLM podcast scripts, but you control the models and voices for The Missing Variable or No Fluff Marketing.
- **Public why:** A private NotebookLM you can run yourself, with any AI model.
- **Jobs:** try AI apps, study a brand or market
- **Use when:** research notebooks with your own sources, turning notes into audio
- **Pairs with:** ItzCrazyKns/Vane, Mintplex-Labs/anything-llm
- **First try:** Ask Claude Code to download the docker-compose file and start it, then open localhost:8502 and add one PDF. (https://www.open-notebook.ai)

### [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) · evergreen · install once · status: new
- **What:** A desktop app where you drop in documents and chat with them using any AI model.
- **Why for you:** Load a folder of readings or DRHP PDFs and ask questions across them, a quick test bed for the Daily Reader's note picking.
- **Public why:** Turns a pile of PDFs and notes into something you can question in plain English, privately.
- **Jobs:** try AI apps, study a brand or market
- **Use when:** asking questions across many PDFs, private document chat
- **Pairs with:** janhq/jan, lfnovo/open-notebook
- **First try:** Install the Windows desktop app, create a workspace, drag in three PDFs and ask what they agree on. (https://anythingllm.com)

### [open-webui/open-webui](https://github.com/open-webui/open-webui) · evergreen · install once · status: new
- **What:** A polished ChatGPT-style web interface you run yourself and point at local or online AI models.
- **Why for you:** Best reference for how a full chat product is laid out (history, documents, model switching) when designing chat screens for your musings.
- **Public why:** Gives you a private, full-featured ChatGPT-like app for any model, and a model of what a mature chat UI looks like.
- **Jobs:** try AI apps, build an app faster
- **Use when:** you want one chat app for several models, studying chat UI patterns
- **Pairs with:** janhq/jan
- **First try:** Install the desktop app from the releases page (or ask Claude Code to run it with pip) and open it in your browser. (https://docs.openwebui.com)

### [pinokiocomputer/pinokio](https://github.com/pinokiocomputer/pinokio) · evergreen · install once · status: new
- **What:** A one-click installer and launcher for hundreds of open-source AI apps (image, video, voice, music).
- **Why for you:** Skips all setup when you want to try a Hugging Face model as a real app, the shortest path from 'saw it' to 'used it'.
- **Public why:** Installs complicated AI apps with one click, so non-coders can run them locally.
- **Jobs:** try AI apps
- **Use when:** an AI app's install steps look scary, trying many AI tools quickly
- **Pairs with:** invoke-ai/InvokeAI
- **First try:** Install Pinokio from pinokio.co, open Discover, and one-click install any image or voice app. (https://pinokio.co)

### [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) · evergreen · needs setup · status: new
- **What:** A chat app for talking to AI characters with custom personalities, memory and group chats.
- **Why for you:** Prototype frontrow comedy personas and crowdwork scenes as character cards before building your own app.
- **Public why:** The most complete open tool for designing and testing AI characters.
- **Jobs:** try AI apps, make games
- **Use when:** designing AI characters, testing persona prompts
- **Pairs with:** janhq/jan
- **First try:** Ask Claude Code to install it from the docs, connect an API key or local model, and import one character card. (https://docs.sillytavern.app)

### [steven2358/awesome-generative-ai](https://github.com/steven2358/awesome-generative-ai) · evergreen · click and use · status: new
- **What:** A long-running curated list of generative AI apps and services for text, image, video and audio.
- **Why for you:** A browsable shelf of consumer AI products to borrow ideas from before brainstorming a new musing.
- **Public why:** One page to scan what AI apps exist in each category.
- **Jobs:** try AI apps
- **Use when:** looking for an AI tool for a job, checking what already exists
- **Pairs with:** pinokiocomputer/pinokio
- **First try:** Open the README, jump to the Audio or Video section and open three tools you have not seen.

### [upscayl/upscayl](https://github.com/upscayl/upscayl) · evergreen · install once · status: new
- **What:** A desktop app that sharpens and enlarges low-resolution images with AI.
- **Why for you:** Rescue small pack shots or old photos for decks, and upscale pixel or game art for last-bencher.
- **Public why:** Makes blurry, small images usable in slides and apps in one click.
- **Jobs:** make it look good, make slides and visuals
- **Use when:** an image is too small for a slide, cleaning up generated art
- **Pairs with:** invoke-ai/InvokeAI
- **First try:** Install from upscayl.org, drag in a small product image, pick 4x and save. (https://upscayl.org)

### [Zackriya-Solutions/meetily](https://github.com/Zackriya-Solutions/meetily) · evergreen · install once · status: new
- **What:** Meetily: a private meeting assistant that records, transcribes and summarises meetings on your own computer.
- **Why for you:** Capture consumer interviews or brand-team calls with local notes; also a reference app for notice-period office-politics features.
- **Public why:** Free, private meeting notes without sending recordings to a cloud service.
- **Jobs:** collect consumer voice, try AI apps
- **Use when:** recording interviews, summarising calls privately
- **Pairs with:** chidiwilliams/buzz
- **First try:** Install the Windows .exe from Releases, record a 2-minute test call and read the summary. (https://meetily.ai)

## e. Consumer and FMCG

### [AlexjComeau/marmalade](https://github.com/AlexjComeau/marmalade) · new · install once · status: new
- **What:** An open-source tracker that asks ChatGPT, Gemini, Perplexity and other AI engines the questions buyers ask, shows which brands they recommend, and gives a ranked list of pages to fix.
- **Why for you:** AI answers are becoming a new shelf for brands; this shows which FMCG brands ChatGPT and Gemini name for a category question, for cents instead of a $144/month tool.
- **Public why:** Find out whether AI assistants recommend your brand or your competitors, and what to change so they name you, without paying for an enterprise GEO tool.
- **Jobs:** study a brand or market
- **Use when:** I want to know which brands AI assistants recommend, I want to track my brand's visibility in AI answers, I want a cheap alternative to paid AEO/GEO tools
- **First try:** Open the demo report in the browser, then have your AI builder install it and run the free site audit on one brand's website. (https://alexjcomeau.github.io/marmalade/)

### [aronhy/marketing-skill-hub](https://github.com/aronhy/marketing-skill-hub) · new · install once · status: new
- **What:** A bundle of marketing skills for AI assistants: a 90-day growth plan, Meta, Google and TikTok ad copy and reviews, UGC video briefs, creator outreach, email and SEO, plus a glossary of 80+ ad metrics with a worked example.
- **Why for you:** Its ad-review skill reads a screenshot of an ads dashboard, no exports or logins, so you can sanity-check a D2C brand's Meta or Google numbers against a written playbook before a review meeting.
- **Public why:** Gives a small team without a marketing department repeatable playbooks for ads, creators and email, and reviews ad results from a plain screenshot.
- **Jobs:** study a brand or market, automate routine work
- **Use when:** I want a second opinion on how my ads are doing, I need ad copy in several angles fast, I want a 90-day marketing plan for a new product
- **First try:** Install the plugin, run growth-strategy for one product you know, then hand the ad-review skill a screenshot of any campaign dashboard.

### [backtrue/thinkwithblack-skill](https://github.com/backtrue/thinkwithblack-skill) · new · click and use · status: new
- **What:** 365 free marketing method cards (English and Traditional Chinese) organised like specialist departments: positioning, pricing, promotions, ad copy, Meta and Google ads, SEO and AI search.
- **Why for you:** A structured method library for brand and shopper problems, useful as a checklist when stress-testing a marketing plan or launch idea against named methods.
- **Public why:** Gives an AI assistant a proven step-by-step marketing method for the exact problem you have, instead of a generic list of tips.
- **Jobs:** study a brand or market, extend Claude
- **Use when:** I don't know which marketing problem to fix first, my ads get clicks but no orders, I need a promotion calendar for a sales season
- **First try:** Open the English index, pick the method for 'customer purchase hesitations', and run it with an AI on one product page. (https://github.com/backtrue/thinkwithblack-skill/blob/main/en/README.md)

### [boringmarketer/boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills) · new · install once · status: new
- **What:** 32 free marketing add-ons for AI builders: research, positioning, copy, landing pages, SEO, AI search, ads, email and content, built from real campaigns.
- **Why for you:** Positioning and launch copy for any musings app; also handy for brand work.
- **Public why:** Helps you explain your app clearly and get it found, with landing-page copy, SEO and launch posts written from your product.
- **Jobs:** extend Claude, study a brand or market, make podcasts and content
- **Use when:** landing page copy is weak, don't know how to describe my app, planning a launch
- **Pairs with:** sherotree/free-backlink-sources
- **First try:** Install the pack, run the start-here step on your app's site and follow the next skill it recommends. (https://boringmarketing.com)

### [dansugc/reverse-engineer-marketing](https://github.com/dansugc/reverse-engineer-marketing) · new · install once · status: new
- **What:** Paste a brand's website and get a report on its whole marketing engine: long-running ads, platforms it buys, SEO, AI search, founders, funnel and how its positioning changed, with evidence for each claim.
- **Why for you:** A fast way to study how an insurgent brand grows. Every claim links to its evidence and unknowns are marked unknown.
- **Public why:** Paste any brand's website and see how it really gets customers, with evidence for every claim.
- **Jobs:** study a brand or market
- **Use when:** studying a competitor brand, marketing teardown, planning a launch
- **Pairs with:** limelit-co/open, context-dot-dev/enrichable
- **First try:** Run it on one D2C brand you know well and check the report against what you know.

### [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) · evergreen · install once · status: new
- **What:** Watches any web page and alerts you when it changes, including price drops, restocks and new products.
- **Why for you:** Track competitor price changes, new SKUs or offer pages on brand and quick-commerce sites without checking by hand.
- **Public why:** Get alerts when a web page changes, with price and restock tracking and price graphs.
- **Jobs:** study a brand or market, find data
- **Use when:** watching competitor prices, new launch or offer alerts, monitoring a brand page
- **Pairs with:** getmaxun/maxun
- **First try:** Ask Claude Code to run it with Docker (or use the hosted plan), add one product page and switch on price tracking. (https://changedetection.io)

### [dubinc/dub.link](https://github.com/dubinc/dub.link) · evergreen · click and use · status: new
- **What:** Short links with click and conversion tracking, so you can see which post, campaign or QR code brought people in.
- **Why for you:** Give each launch post or poster QR code its own link and see which channel actually sent players.
- **Public why:** Branded short links and QR codes with click analytics, to see which campaign or channel works.
- **Jobs:** study a brand or market, build an app faster
- **Use when:** tracking campaign links, QR codes on packs or posters, which channel drove signups
- **Pairs with:** gitroomhq/postiz-app, umami-software/umami
- **First try:** Sign up on dub.co, shorten your app's link, add it to one post and check the click map after a day. (https://dub.co)

### [EdoStra/Marketing-for-Founders](https://github.com/EdoStra/Marketing-for-Founders) · evergreen · click and use · status: new
- **What:** A large list of practical, low-budget marketing resources: launch sites, Reddit, SEO, AI search, email, ads and more.
- **Why for you:** A launch playbook for musing apps, e.g. where to post last-bencher and how to market on Reddit with no budget.
- **Public why:** Practical, low-budget marketing resources for getting a product's first users, sorted by channel.
- **Jobs:** build an app faster, study a brand or market
- **Use when:** launching a side project, finding launch sites, planning low-budget marketing
- **Pairs with:** dubinc/dub.link, gitroomhq/postiz-app
- **First try:** Open the 'Places To Launch Your Startup' section and shortlist three sites for your next musing app.

### [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) · evergreen · click and use · status: new
- **What:** A social media scheduler that plans and posts to Instagram, LinkedIn, X, YouTube, Reddit and more from one calendar, with analytics.
- **Why for you:** Schedule launch posts for a musing app or Substack Notes across channels from one place.
- **Public why:** An open alternative to Buffer or Hootsuite for planning and scheduling posts across many networks.
- **Jobs:** build an app faster
- **Use when:** launching an app on social, planning a week of posts, posting to many networks
- **Pairs with:** dubinc/dub.link
- **First try:** Sign up on postiz.com, connect one LinkedIn or X account and schedule a post for tomorrow. (https://postiz.com)

### [google/meridian](https://github.com/google/meridian) · evergreen · needs setup · status: new
- **What:** Google's open marketing-mix model that estimates how much each media channel drove sales, with a Colab notebook and a scenario planner.
- **Why for you:** The current reference for marketing measurement; useful to understand what an MMM vendor is doing with brand spend data.
- **Public why:** Free, open marketing-mix modelling from Google, to see which channels drive sales and how to shift budget.
- **Jobs:** study a brand or market
- **Use when:** judging an MMM vendor's output, learning how MMM works, budget split across channels
- **First try:** Open the Getting Started Colab notebook from the README and run it on the bundled sample data, top to bottom.

### [HiEventsDev/hi.events](https://github.com/HiEventsDev/hi.events) · evergreen · click and use · status: new
- **What:** An open event ticketing tool: event pages, ticket sales, check-in and attendee lists.
- **Why for you:** Useful for running sampling events or stand-up nights with sign-ups and check-in.
- **Public why:** If your project sells tickets or runs events, this gives you a proper event page, payments and QR check-in.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** sell tickets for my event, manage RSVPs and check-in, workshop or meetup sign-ups
- **Pairs with:** lukevella/rallly, woocommerce/woocommerce
- **First try:** Create a free event on the hosted version, add one free ticket type and open the public event page. (https://hi.events)

### [invoiceninja/invoiceninja](https://github.com/invoiceninja/invoiceninja) · evergreen · click and use · status: new
- **What:** An invoicing app for quotes, invoices, payments, expenses and a client portal, available hosted or self-hosted.
- **Why for you:** Simple invoicing if a side project starts taking paid work.
- **Public why:** Lets a small business or freelancer send professional invoices and take online payments without building billing. Source-available (Elastic licence), not fully open source.
- **Jobs:** make it production-ready
- **Use when:** I need to send invoices, clients should pay online, track paid and unpaid bills
- **Pairs with:** polarsource/polar
- **First try:** Create an account on invoiceninja.com and send yourself a test invoice. (https://www.invoiceninja.com)
- **Notes:** Elastic-2.0 licence: source-available, not open source.

### [knadh/listmonk](https://github.com/knadh/listmonk) · evergreen · needs setup · status: new
- **What:** A self-hosted newsletter and mailing list manager with a clean dashboard, templates and campaign stats.
- **Why for you:** Run a mailing list for The Daily Reader-style digests or a musing app's users without per-subscriber fees.
- **Public why:** Free, fast newsletter and mailing list software you run yourself, from an Indian team.
- **Jobs:** build an app faster
- **Use when:** starting a newsletter, emailing app users, avoiding Mailchimp costs
- **Pairs with:** dubinc/dub.link
- **First try:** Ask Claude Code to start listmonk with its Docker compose file, log in, import a 5-row CSV and send a test campaign to yourself. (https://listmonk.app)

### [limelit-co/open](https://github.com/limelit-co/open) · new · click and use · status: new
- **What:** Tracks how ChatGPT, Claude, Perplexity, Gemini and Google AI answers mention and cite a brand versus competitors (also called AEO or GEO).
- **Why for you:** Shoppers increasingly ask AI 'which shampoo for X'. This shows which brands come up and which sources the AI trusts.
- **Public why:** See which brands ChatGPT and other AI assistants recommend in a category, and which sources they trust.
- **Jobs:** study a brand or market
- **Use when:** checking a brand's AI search visibility, category research, content or SEO planning
- **Pairs with:** dansugc/reverse-engineer-marketing
- **First try:** Click through the live demo's ranking and 'top cited sites' screens. (https://demo.limelit.co)

### [openfoodfacts/open-prices](https://github.com/openfoodfacts/open-prices) · evergreen · click and use · status: new
- **What:** A crowdsourced, open database of real shelf prices of products worldwide, added by people from receipts and price-tag photos.
- **Why for you:** Open price points on packaged goods by barcode and store, a sibling to the Open Food Facts product data already in the catalog.
- **Public why:** A free public database of product prices collected from shoppers' receipts and price tags.
- **Jobs:** find data, study a brand or market
- **Use when:** checking shelf prices by product, price comparisons across stores, adding price data to an app
- **First try:** Open prices.openfoodfacts.org, search a common FMCG product and see which countries and stores have prices. (https://prices.openfoodfacts.org)

### [openfoodfacts/openfoodfacts-server](https://github.com/openfoodfacts/openfoodfacts-server) · evergreen · click and use · status: new
- **What:** Open Food Facts: a free, open database of millions of packaged food products with ingredients, nutrition, labels and photos, plus a free API.
- **Why for you:** The best open source of real pack-level food data: compare ingredients and claims across a category, or power a food app.
- **Public why:** Free data on millions of packaged foods: ingredients, nutrition, labels and photos.
- **Jobs:** find data, study a brand or market
- **Use when:** food or FMCG category analysis, building a food or nutrition app, needing product-level data
- **Pairs with:** context-dot-dev/enrichable
- **First try:** Search the website for one category (e.g. biscuits in India) and look at what fields exist. (https://world.openfoodfacts.org)

### [opensourcepos/opensourcepos](https://github.com/opensourcepos/opensourcepos) · evergreen · needs setup · status: new
- **What:** A web-based point-of-sale system for small shops with sales, stock, receipts, barcodes and reports.
- **Why for you:** Reference for retail counter flows when thinking about small-shop apps.
- **Public why:** A working shop till for a small store, or a reference for how billing, stock and receipts fit together in a POS app.
- **Jobs:** make it production-ready
- **Use when:** building a billing app for a shop, need a simple till, printing receipts and barcodes
- **Pairs with:** inventree/InvenTree
- **First try:** Log into the public demo at demo.opensourcepos.org and ring up a test sale. (https://demo.opensourcepos.org/)

### [StJudeWasHere/seonaut](https://github.com/StJudeWasHere/seonaut) · evergreen · needs setup · status: new
- **What:** A website audit tool that crawls your site and lists SEO problems like broken links, missing titles and slow pages in a browser dashboard.
- **Why for you:** Health-check your blog or a musing site before launch, so it can be found in search and AI answers.
- **Public why:** Open-source SEO site audit with a web dashboard, a free alternative to paid crawlers.
- **Jobs:** study a brand or market, build an app faster
- **Use when:** before launching a site, auditing a brand website, fixing broken links and titles
- **Pairs with:** towfiqi/serpbear
- **First try:** Ask Claude Code to start it with Docker Compose, open localhost:9000 and crawl your own site.

### [towfiqi/serpbear](https://github.com/towfiqi/serpbear) · evergreen · needs setup · status: new
- **What:** A simple tracker that shows where your site ranks on Google for chosen keywords, with email alerts.
- **Why for you:** Track whether your blog or a musing app's landing page climbs for its target searches.
- **Public why:** Free Google keyword rank tracking with a clean dashboard, an open alternative to paid rank trackers.
- **Jobs:** study a brand or market
- **Use when:** checking Google rankings, comparing your site with a competitor, after an SEO change
- **Pairs with:** StJudeWasHere/seonaut
- **First try:** Ask Claude Code to start the Docker image, add your blog and five keywords, and check the first rankings.

### [twentyhq/twenty](https://github.com/twentyhq/twenty) · evergreen · click and use · status: new
- **What:** A modern open-source CRM for tracking contacts, companies and deals, with a hosted version or self-hosting.
- **Why for you:** A clean way to track brand or retailer contacts and follow-ups.
- **Public why:** Gives a small business or side project a proper customer list and sales pipeline that looks like modern paid CRMs.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** tracking customers and leads, my business needs a simple sales pipeline
- **Pairs with:** n8n-io/n8n
- **First try:** Sign up at twenty.com, import a CSV of contacts and make a deals board. (https://twenty.com)

### [woocommerce/woocommerce](https://github.com/woocommerce/woocommerce) · evergreen · install once · status: new
- **What:** The most widely used open store plugin for WordPress: products, cart, checkout, payments and digital downloads.
- **Why for you:** Quick way to stand up a test D2C storefront to try pricing or bundle ideas.
- **Public why:** Turn a simple website into a real online shop, including selling digital files, with one-click installs on most web hosts.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** I want to sell my products online, sell digital downloads, add a shop to my site
- **Pairs with:** HiEventsDev/hi.events
- **First try:** On a host with one-click WordPress, install the WooCommerce plugin and run its setup wizard with one test product. (https://woocommerce.com)

## f. Plug-and-play trending

### [4ian/GDevelop](https://github.com/4ian/GDevelop) · evergreen · click and use · status: new
- **What:** A full no-code game engine that runs in the browser or as an app, with events instead of code and one-click publishing.
- **Why for you:** A no-code way to prototype the last-bencher game and publish to web or mobile.
- **Public why:** Make real 2D or 3D games without coding, with templates, an asset store and export to web, Android and iOS.
- **Jobs:** make games
- **Use when:** I want to make a game without coding, publish my game to phones, start from a game template
- **Pairs with:** ellisonleao/magictools, game-icons/icons
- **First try:** Open the web editor, start from a platformer template, change one sprite and press Preview. (https://editor.gdevelop.io)

### [actualbudget/actual](https://github.com/actualbudget/actual) · evergreen · install once · status: new
- **What:** A free, local-first personal budgeting app with envelope budgeting, reports and bank import.
- **Why for you:** A strong reference for what a polished money tracker does, before building any tracker of your own.
- **Public why:** Use it as-is or as the bar for your own finance tracker: categories, budgets, reports and syncing done right.
- **Jobs:** analyse data, build an app faster
- **Use when:** I'm building a budget or expense tracker, want a ready money app, ideas for finance tracker features
- **Pairs with:** ellite/Wallos
- **First try:** Download the desktop app, create a budget, and import one month of transactions from a CSV. (https://actualbudget.org)

### [ankitects/anki](https://github.com/ankitects/anki) · evergreen · click and use · status: new
- **What:** Anki: the reference spaced-repetition flashcard app on desktop, web and phones.
- **Why for you:** A gold standard for how review and memory scheduling should feel in any learning musing.
- **Public why:** If you are building a flashcard or study app, Anki shows how spaced repetition, decks and review screens should work.
- **Jobs:** build an app faster
- **Use when:** I'm building a flashcard app, how spaced repetition works, study app features to copy
- **Pairs with:** mawoka-myblock/ClassQuiz
- **First try:** Install Anki, download a shared deck, and do one review session to feel the scheduling. (https://apps.ankiweb.net)

### [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) · evergreen · click and use · status: new
- **What:** A curated list of 1,000+ Claude skills and plugins grouped by job, from documents to marketing to media.
- **Why for you:** Browse the business, marketing and writing sections for skills to borrow for the Studio and brand work.
- **Public why:** A big menu of ready-made Claude add-ons sorted by what they do.
- **Jobs:** build an app faster
- **Use when:** looking for a skill before writing one, extending Claude for a new task
- **Pairs with:** anthropics/skills, punkpeye/awesome-mcp-servers
- **First try:** Open the README, scan Business and Marketing, and pick one skill to install.

### [datalab-to/marker](https://github.com/datalab-to/marker) · evergreen · install once · status: new
- **What:** Converts PDFs, images and Office files to Markdown or JSON with tables, equations and images kept, plus a simple local browser viewer.
- **Why for you:** A second engine for hard PDFs (scanned annual reports, research papers) when docling's tables come out messy.
- **Public why:** High-accuracy PDF to Markdown with a point-and-click local viewer.
- **Jobs:** find data
- **Use when:** academic papers with equations, docling output is not good enough
- **Pairs with:** docling-project/docling, ocrmypdf/OCRmyPDF
- **First try:** Ask Claude Code to pip install marker-pdf, then run marker_gui --port 8000 and drop in one PDF.
- **Notes:** Model weights are free only for personal use and firms under $5M revenue.

### [discourse/discourse](https://github.com/discourse/discourse) · evergreen · needs setup · status: new
- **What:** The best-known open forum software: discussion boards, chat, trust levels and moderation.
- **Why for you:** A proper community space for readers or listeners of a newsletter or podcast.
- **Public why:** Gives your project a real community home with threads, notifications, moderation and sign-in, instead of a group chat.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** I want a community forum for my users, membership community, place for feedback and discussion
- **Pairs with:** TryGhost/Ghost
- **First try:** Browse meta.discourse.org to see it in action, then try the free trial or the official one-server install guide. (https://www.discourse.org)

### [docling-project/docling](https://github.com/docling-project/docling) · evergreen · install once · status: new
- **What:** Turns PDFs, Word, PowerPoint, Excel, web pages and images into clean Markdown, keeping tables and layout.
- **Why for you:** Convert DRHPs, industry reports and agency decks into clean text with tables intact, ready for your library or Claude.
- **Public why:** The most complete open tool for turning messy documents into text an AI can read, with its own Claude connector.
- **Jobs:** find data, extend Claude
- **Use when:** PDF has tables you need to keep, feeding long reports to Claude, batch-converting a folder of decks
- **Pairs with:** microsoft/markitdown, opendatalab/MinerU
- **First try:** Ask Claude Code to run pip install docling, then docling "path\to\report.pdf" and open the Markdown it writes.

### [gildas-lormeau/SingleFile](https://github.com/gildas-lormeau/SingleFile) · evergreen · click and use · status: new
- **What:** A browser extension that saves a full web page, images and all, as one HTML file.
- **Why for you:** Archive brand pages, product listings and news as evidence snapshots before they change or vanish.
- **Public why:** Keeps an exact copy of any web page in a single file.
- **Jobs:** study a brand or market, find data
- **Use when:** a page might change or disappear, keeping proof of a listing or claim
- **Pairs with:** obsidianmd/obsidian-clipper
- **First try:** Install from the Chrome or Edge store and save one product page with one click.

### [hyeonsang010716/OpenDocKit](https://github.com/hyeonsang010716/OpenDocKit) · new · install once · status: new
- **What:** Turns PDF, Word, PowerPoint, Excel, EPUB, email and image files into clean Markdown, keeping tables, speaker notes and charts (as data tables), with no GPU or model download.
- **Why for you:** Reports and decks in your reading pile lose their tables and chart numbers in plain text extraction; this keeps PPT charts as data tables and speaker notes as text.
- **Public why:** Get clean, structured text out of messy real-world documents, including charts and tables, ready to paste into any AI.
- **Jobs:** analyse data, use open AI models
- **Use when:** I want to feed reports and decks to an AI, I need the numbers inside PowerPoint charts, PDF tables come out garbled
- **First try:** Have your AI builder install it and convert one chart-heavy industry deck; check whether the chart numbers came through. (https://pypi.org/project/opendockit/)

### [iSoron/uhabits](https://github.com/iSoron/uhabits) · evergreen · click and use · status: new
- **What:** Loop Habit Tracker: a well-loved open Android app for tracking habits with streaks, scores and charts.
- **Why for you:** A model for habit-loop design and simple, honest progress charts.
- **Public why:** The reference habit tracker: copy its ideas for streaks, habit strength scores and reminders into your own app.
- **Jobs:** build an app faster, make it look good
- **Use when:** I'm building a habit tracker, how should streaks and scores work, make my tracker more motivating
- **Pairs with:** actualbudget/actual
- **First try:** Install Loop from F-Droid or the Play Store, add two habits, and look at the habit score chart.

### [karakeep-app/karakeep](https://github.com/karakeep-app/karakeep) · evergreen · install once · status: new
- **What:** A bookmark keeper for links, notes, images and PDFs that auto-tags and summarises them with AI (formerly Hoarder).
- **Why for you:** Shows auto-tagging done well, close to your library tagging engine; also a home for links the Daily Reader might use.
- **Public why:** Saves everything you find online and organises it with AI tags.
- **Jobs:** find data, try AI apps
- **Use when:** too many saved links, auto-tagging a reading pile
- **Pairs with:** obsidianmd/obsidian-clipper
- **First try:** Open the read-only demo at try.karakeep.com to see the tagging, then decide on cloud or Docker. (https://try.karakeep.com)

### [KnifeLemon/Filee](https://github.com/KnifeLemon/Filee) · new · install once · status: new
- **What:** A free desktop file converter: drag files and drop them on a format to convert images, PDF, Word, Excel, PowerPoint, e-books, fonts and more, offline.
- **Why for you:** Quick offline conversion of decks, PDFs and images without upload.
- **Public why:** Turns images, documents and fonts into the format your app needs (e.g. smaller web images) without uploading files anywhere.
- **Jobs:** automate routine work, make it production-ready
- **Use when:** images too big for my site, need a file in another format, don't want to upload private files
- **Pairs with:** microsoft/markitdown, Stirling-Tools/Stirling-PDF
- **First try:** Install it, select your app's images, and drop them on the WebP option to shrink them. (https://filee.sh)

### [LinkStackOrg/LinkStack](https://github.com/LinkStackOrg/LinkStack) · evergreen · install once · status: new
- **What:** A self-hosted link-in-bio page, like Linktree, with themes and click stats.
- **Why for you:** One page linking all musings, the newsletter and the podcast, owned outright.
- **Public why:** Your own link-in-bio page for social profiles, with themes and click counts, without a paid service.
- **Jobs:** make it look good, make podcasts and content
- **Use when:** I need a link-in-bio page, one page for all my links, Linktree alternative
- **Pairs with:** arthelokyo/astrowind
- **First try:** Try the demo on linkstack.org, then install it on any PHP web host with the one-zip setup. (https://linkstack.org)

### [localsend/localsend](https://github.com/localsend/localsend) · evergreen · install once · status: new
- **What:** Send files between your phone and laptop over Wi-Fi, no internet or account needed.
- **Why for you:** Move test builds, screenshots and recordings between phone and PC while testing your games.
- **Public why:** An AirDrop that works across Windows, Android, iPhone and Mac.
- **Jobs:** build an app faster
- **Use when:** moving files from phone to laptop, sharing builds for testing
- **Pairs with:** ShareX/ShareX
- **First try:** Install on your laptop (winget or store) and phone, then send one screenshot across. (https://localsend.org)

### [mawoka-myblock/ClassQuiz](https://github.com/mawoka-myblock/ClassQuiz) · evergreen · click and use · status: new
- **What:** An open, Kahoot-style live quiz app where players join with a code on their phones.
- **Why for you:** Fun for team sessions or a live audience round, like a crowdwork quiz.
- **Public why:** Ready live quiz game for classes, parties or events, and a model if you are building your own quiz app.
- **Jobs:** make games, build an app faster
- **Use when:** I want to make a quiz app, live quiz for my class or event, Kahoot alternative
- **Pairs with:** ankitects/anki, baptisteArno/typebot.io
- **First try:** Create a free account on classquiz.de, make a 5-question quiz, and join it from your phone. (https://classquiz.de)

### [microsoft/markitdown](https://github.com/microsoft/markitdown) · evergreen · install once · status: new
- **What:** Converts PDFs, Word, PowerPoint, Excel and more into clean Markdown text that AI can read.
- **Why for you:** Claude Code can install it in one go to turn reports and decks into text for your readings library and tension work.
- **Public why:** The simplest way to turn office files into text an AI can work with.
- **Jobs:** find data, build an app faster
- **Use when:** feeding a PDF or deck to an AI, extracting tables from Excel or Word
- **Pairs with:** anthropics/skills, Stirling-Tools/Stirling-PDF
- **First try:** Ask Claude Code to pip install markitdown and convert one PPTX into Markdown.

### [microsoft/PowerToys](https://github.com/microsoft/PowerToys) · evergreen · install once · status: new
- **What:** Microsoft's free set of 30+ Windows add-ons: window layouts, text grabber, colour picker, quick launcher and more.
- **Why for you:** Text Extractor and Color Picker save time pulling text and brand colours from screenshots for decks and app themes.
- **Public why:** Makes everyday Windows work faster with small, useful tools.
- **Jobs:** make slides and visuals, build an app faster
- **Use when:** grabbing text from an image, picking an exact colour from screen
- **Pairs with:** ShareX/ShareX
- **First try:** Install from the Microsoft Store, press Win+Shift+T and copy text from any screenshot.

### [n8n-io/n8n](https://github.com/n8n-io/n8n) · evergreen · needs setup · status: new
- **What:** A visual drag-and-drop tool for automating tasks between apps, with AI steps and 1,500+ connectors.
- **Why for you:** Automate digest-style flows (fetch feeds, summarise, email) like The Daily Reader without writing scripts.
- **Public why:** Connects your apps and automates repetitive work without code.
- **Jobs:** build an app faster, collect consumer voice
- **Use when:** a repeated task across apps, scheduled fetch-and-summarise jobs
- **Pairs with:** punkpeye/awesome-mcp-servers
- **First try:** Ask Claude Code to start n8n with Docker, open localhost:5678 and import a template workflow. (https://n8n.io)

### [NickeManarin/ScreenToGif](https://github.com/NickeManarin/ScreenToGif) · evergreen · install once · status: new
- **What:** Records part of your screen and lets you trim and edit it frame by frame into a GIF or video.
- **Why for you:** Make short looping GIFs of last-bencher gameplay for posts and the project page.
- **Public why:** Simple way to make polished demo GIFs with frame editing.
- **Jobs:** make games, make slides and visuals
- **Use when:** making a demo GIF, trimming a screen recording
- **Pairs with:** ShareX/ShareX
- **First try:** Install from the Microsoft Store, record 10 seconds of your app and delete extra frames. (https://www.screentogif.com)

### [obsidianmd/obsidian-clipper](https://github.com/obsidianmd/obsidian-clipper) · evergreen · click and use · status: new
- **What:** A browser extension that saves and highlights web pages as clean Markdown files.
- **Why for you:** Clip articles straight into Markdown, the same format as your readings folder, ready for tagging.
- **Public why:** Turns any web article into a tidy, offline Markdown note.
- **Jobs:** find data, study a brand or market
- **Use when:** saving an article as a note, building a reading library
- **Pairs with:** gildas-lormeau/SingleFile, karakeep-app/karakeep
- **First try:** Add it from the Chrome or Edge store and clip one article to Markdown. (https://chromewebstore.google.com/detail/obsidian-web-clipper/cnjifjpddelmedmihgijeibhnjfabmlf)

### [ocrmypdf/OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) · evergreen · needs setup · status: new
- **What:** Adds a searchable, copyable text layer to scanned PDFs so you can search and copy from them.
- **Why for you:** Make scanned invoices, store-audit sheets and old reports searchable before they go into Claude or your library.
- **Public why:** The standard free tool for making scanned PDFs searchable, keeping the original look.
- **Jobs:** find data, automate routine work
- **Use when:** PDF is just page images, before text extraction, batch-cleaning a scan folder
- **Pairs with:** docling-project/docling, Stirling-Tools/Stirling-PDF
- **First try:** Ask Claude Code to install it (via WSL: apt install ocrmypdf), then run ocrmypdf scan.pdf searchable.pdf and try Ctrl+F on the result.

### [opendatalab/MinerU](https://github.com/opendatalab/MinerU) · evergreen · click and use · status: new
- **What:** Reads PDFs, scans and Office files into clean text with page locations for citing, and has free browser demos.
- **Why for you:** Try it in the browser on a scanned report page before installing anything; page locators help when citing reports.
- **Public why:** Strong on scanned and complex layouts, and testable online with no install.
- **Jobs:** find data, try AI apps
- **Use when:** scanned or image-heavy PDFs, need page-level citations, quick test with no install
- **Pairs with:** datalab-to/marker, docling-project/docling
- **First try:** Open the Hugging Face demo, upload one scanned report page, and download the Markdown. (https://huggingface.co/spaces/opendatalab/MinerU)

### [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) · evergreen · click and use · status: new
- **What:** The largest curated list of MCP connectors that let Claude reach apps, files, databases and websites.
- **Why for you:** Find connectors (search, data, finance) to plug into Claude for tension and evidence work without coding.
- **Public why:** The go-to directory for connecting Claude to other tools.
- **Jobs:** build an app faster, find data
- **Use when:** Claude needs access to an app, looking for a data connector
- **Pairs with:** ComposioHQ/awesome-claude-skills, n8n-io/n8n
- **First try:** Open the Search & Data Extraction section on glama.ai and pick one connector to add. (https://glama.ai/mcp/servers)

### [ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev) · evergreen · click and use · status: new
- **What:** A long, curated list of online services with real free tiers: hosting, email, forms, databases, AI and more.
- **Why for you:** Pick free hosting, forms and email-sending for your musings apps and newsletter automations without a credit card.
- **Public why:** The classic directory for running a small project on free tiers.
- **Jobs:** build an app faster, automate routine work
- **Use when:** need free hosting or a database, free email or form service, keeping a side project at zero cost
- **First try:** Search the README for 'Forms' and 'Email' and note one free option for your next app.

### [ShareX/ShareX](https://github.com/ShareX/ShareX) · evergreen · install once · status: new
- **What:** A free Windows tool for screenshots, screen recordings, GIFs, annotations and on-screen text capture.
- **Why for you:** Record game demos and annotated screenshots of your musings for READMEs, Substack posts and feedback.
- **Public why:** The most capable free screenshot and screen-recording tool on Windows.
- **Jobs:** make slides and visuals, make games
- **Use when:** showing an app in action, annotating a screenshot
- **Pairs with:** microsoft/PowerToys, NickeManarin/ScreenToGif
- **First try:** Install from getsharex.com, press Shift+PrintScreen to record a region as a GIF. (https://getsharex.com)

### [Stirling-Tools/Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) · evergreen · install once · status: new
- **What:** An all-in-one PDF toolbox: merge, split, compress, convert, sign, redact and OCR, without uploading files anywhere.
- **Why for you:** Handle DRHPs and industry report PDFs (split chapters, OCR scans) privately instead of online PDF sites.
- **Public why:** Every PDF tool you need in one private app.
- **Jobs:** find data, build an app faster
- **Use when:** splitting or merging big PDFs, OCR on scanned reports
- **Pairs with:** microsoft/markitdown
- **First try:** Install the desktop app, open a large report and split out one chapter. (https://stirling.com)

### [wger-project/wger](https://github.com/wger-project/wger) · evergreen · click and use · status: new
- **What:** An open fitness and workout tracker with exercise library, routines, nutrition and weight logs.
- **Why for you:** A reference for logging, routines and progress charts in any personal tracker.
- **Public why:** Ready fitness tracker, or a model of a mature tracker with routines, logs and progress charts to copy from.
- **Jobs:** build an app faster
- **Use when:** I'm building a workout or diet tracker, exercise database for my app, progress charts ideas
- **Pairs with:** iSoron/uhabits
- **First try:** Make a free account on wger.de, build a 3-day routine, and log one workout. (https://wger.de)

### [zotero/zotero](https://github.com/zotero/zotero) · evergreen · install once · status: new
- **What:** A free app to collect, organise, annotate and cite research papers and reports.
- **Why for you:** Keep the Daily Reader's research papers and source PDFs in one searchable library with notes.
- **Public why:** The standard free tool for managing research papers and citations.
- **Jobs:** find data, study a brand or market
- **Use when:** managing many papers, citing sources in a write-up
- **Pairs with:** microsoft/markitdown, obsidianmd/obsidian-clipper
- **First try:** Install Zotero and its browser connector, then save one paper from a journal page. (https://www.zotero.org)

## g. Analyse data without code

### [antonycourtney/tad](https://github.com/antonycourtney/tad) · evergreen · install once · status: new
- **What:** A desktop viewer that opens huge CSV or Parquet files instantly and lets you pivot and filter them.
- **Why for you:** Opens the multi-lakh-row distributor or panel extracts that freeze Excel, and pivots them by district or SKU in seconds.
- **Public why:** Opens CSVs too large for Excel and gives you fast pivots and filters with no setup.
- **Jobs:** analyse data
- **Use when:** a CSV is too big for Excel, quick pivot on a raw data dump, checking a file before sending it on
- **Pairs with:** OpenRefine/OpenRefine, sqlitebrowser/sqlitebrowser
- **First try:** Install the Windows setup file, open a large CSV, then use the Pivot panel to group by state and see row counts. (https://www.tadviewer.com/)

### [apache/echarts](https://github.com/apache/echarts) · evergreen · install once · status: new
- **What:** A powerful free chart library with dozens of chart types, including heatmaps, funnels, gauges and animated dashboards.
- **Why for you:** Handles heatmaps, funnels and cohort-style grids that simpler chart libraries skip.
- **Public why:** Use when you need fancier charts than the basics: heatmaps, funnels, gauges, calendars or charts with thousands of points.
- **Jobs:** analyse data, make slides and visuals
- **Use when:** need a heatmap or funnel chart, lots of data points, want an eye-catching dashboard
- **Pairs with:** recharts/recharts
- **First try:** Browse the ECharts examples gallery, pick one and edit it live in the browser. (https://echarts.apache.org)

### [appsmithorg/appsmith](https://github.com/appsmithorg/appsmith) · evergreen · click and use · status: new
- **What:** A drag-and-drop builder for internal tools and dashboards on top of spreadsheets, databases and APIs.
- **Why for you:** Build a simple outlet-tracker or audit dashboard on a Google Sheet without front-end work.
- **Public why:** Make an admin panel or dashboard for your app's data (users, orders, sign-ups) by dragging tables, charts and forms.
- **Jobs:** analyse data, build an app faster
- **Use when:** I need an admin page for my app, dashboard over my Google Sheet, internal tool for my team
- **Pairs with:** gristlabs/grist-core, metabase/metabase
- **First try:** Sign up on the free cloud, connect a Google Sheet, and drop a table and a chart onto a page. (https://www.appsmith.com)

### [ellite/Wallos](https://github.com/ellite/Wallos) · evergreen · install once · status: new
- **What:** A self-hosted tracker for subscriptions and recurring payments, with costs, reminders and stats.
- **Why for you:** Shows a clean way to present recurring spend, the same idea as repeat-purchase views.
- **Public why:** Ready-made subscription tracker, or a model for adding recurring payments and renewal reminders to your own tracker.
- **Jobs:** analyse data, build an app faster
- **Use when:** track my subscriptions, renewal reminders in my app, monthly cost overview
- **Pairs with:** actualbudget/actual
- **First try:** Run it with the one-line Docker command from the README, add three subscriptions, and view the stats page.

### [gristlabs/grist-core](https://github.com/gristlabs/grist-core) · evergreen · click and use · status: new
- **What:** A spreadsheet that works like a database: linked tables, clean formulas, forms and dashboards, with a free desktop app (grist-desktop).
- **Why for you:** Holds a sampling or store-audit programme as linked tables (outlets, visits, photos, scores) instead of one sprawling Excel that breaks.
- **Public why:** A friendlier step up from Excel when your data has several connected lists, and it runs free online or on your own computer.
- **Jobs:** analyse data, run field audits, build an app faster
- **Use when:** tracking outlets, visits and scores together, a shared tracker that outgrew Excel, need a simple form plus a summary view
- **Pairs with:** Kanaries/graphic-walker, OpenRefine/OpenRefine
- **First try:** At docs.getgrist.com, create a new document, import an outlet CSV, add a second table for visits and link it to outlets with a Reference column. (https://docs.getgrist.com)

### [Kanaries/graphic-walker](https://github.com/Kanaries/graphic-walker) · evergreen · click and use · status: new
- **What:** A Tableau-style drag-and-drop chart builder that runs in the browser: drop in a CSV and drag columns onto axes.
- **Why for you:** Fastest way to slice a retailer-panel or store-audit CSV by state, channel or SKU without building a pivot in Excel first.
- **Public why:** Gives you Tableau-like drag-and-drop exploration of a CSV for free, in the browser, with no account.
- **Jobs:** analyse data, make slides and visuals
- **Use when:** first look at a new CSV, quick cuts by region or channel for a deck, checking a hunch before asking for a proper analysis
- **Pairs with:** microsoft/data-formulator, rawgraphs/rawgraphs-app
- **First try:** Open the playground, click Create Dataset, drop in a sales or audit CSV, then drag State to the X axis and Sales to Y. (https://graphic-walker.kanaries.net/)

### [metabase/metabase](https://github.com/metabase/metabase) · evergreen · needs setup · status: new
- **What:** An open-source dashboard tool where you build charts by clicking through questions, and can upload CSVs as tables.
- **Why for you:** A standing dashboard for a long sampling or audit programme that the brand team can open themselves, rather than a weekly deck rebuild.
- **Public why:** The most approachable free dashboard tool: point-and-click questions, saved dashboards, and sharing with a team.
- **Jobs:** analyse data, make slides and visuals
- **Use when:** a dashboard many people check weekly, programme tracking over months, replacing a recurring Excel report
- **Pairs with:** gristlabs/grist-core, sqlitebrowser/sqlitebrowser
- **First try:** Ask Claude Code to run the Metabase Docker image (or the .jar with Java), open localhost:3000, connect the sample database and click New > Question. (https://www.metabase.com/start/oss/)

### [microsoft/data-formulator](https://github.com/microsoft/data-formulator) · evergreen · install once · status: new
- **What:** A Microsoft Research app where you ask for a chart in plain words and drag fields, and AI reshapes the data to draw it.
- **Why for you:** Ask for monthly repeat rate by first-purchase cohort against an order CSV and get the reshaped table and chart, without writing the cohort logic yourself.
- **Public why:** Turns plain-English questions about a spreadsheet into charts, doing the data reshaping (pivots, rolling averages, groupings) for you.
- **Jobs:** analyse data, try AI apps
- **Use when:** the chart needs data reshaped first, cohort, repeat or trend views from raw orders, no analyst free this week
- **Pairs with:** Kanaries/graphic-walker, motherduckdb/mcp-server-motherduck
- **First try:** Try the hosted demo with a sample dataset; if it suits, have Claude Code run `uvx data_formulator` and load your own CSV at localhost:5567. (https://data-formulator.ai)

### [motherduckdb/mcp-server-motherduck](https://github.com/motherduckdb/mcp-server-motherduck) · evergreen · install once · status: new
- **What:** A connector that lets Claude run fast database queries over your local CSV or Parquet files using DuckDB.
- **Why for you:** Let Claude compute repeat, churn and cohort tables straight from big order or panel CSVs on your drive, instead of pasting samples into chat.
- **Public why:** Gives Claude a proper analysis engine for large local spreadsheets, so answers are computed on all rows, not guessed from a sample.
- **Jobs:** analyse data, extend Claude
- **Use when:** CSV too big to paste into chat, repeatable cohort or churn numbers, asking Claude questions across several files
- **Pairs with:** anthropics/skills, microsoft/data-formulator
- **First try:** In Claude Code run: claude mcp add --scope user duckdb --transport stdio -- uvx mcp-server-motherduck --db-path :memory: --read-write --allow-switch-databases, then ask it to summarise a CSV by path.

### [nocodb/nocodb](https://github.com/nocodb/nocodb) · evergreen · install once · status: new
- **What:** A free, open-source Airtable alternative: a spreadsheet that is really a database, with grid, kanban, gallery and form views and a ready API.
- **Why for you:** When a musing outgrows a JSON file (trackers, catalogs, survey responses), this gives a spreadsheet you can edit by hand and an app can read from.
- **Public why:** Turn a spreadsheet into a real database with forms, views and an API, without code and without paying per seat.
- **Jobs:** analyse data, build an app faster
- **Use when:** my spreadsheet has become a database, I want a form that fills a table, my app needs data I can edit by hand
- **First try:** Try the hosted version free, import one CSV, and switch it to kanban and gallery views. (https://nocodb.com)

### [OpenRefine/OpenRefine](https://github.com/OpenRefine/OpenRefine) · evergreen · install once · status: new
- **What:** A free desktop tool that cleans messy spreadsheets: merges spelling variants, splits columns and fixes formats in bulk.
- **Why for you:** Fixes the classic distributor/outlet CSV mess ("Sri Balaji Stores" vs "SRI BALAJI STORE", stray spaces in pincodes) before any repeat or churn analysis.
- **Public why:** The standard free tool for cleaning messy lists before you analyse them, with clustering that finds near-duplicate names automatically.
- **Jobs:** analyse data
- **Use when:** outlet or retailer names are spelt five ways, a CSV needs bulk fixing before analysis, merging lists from two field agencies
- **Pairs with:** antonycourtney/tad, gristlabs/grist-core, keplergl/kepler.gl
- **First try:** Download the Windows build with Java included, open your outlet CSV, then on the outlet-name column choose Edit cells > Cluster and edit to merge duplicate store names. (https://openrefine.org/download)

### [recharts/recharts](https://github.com/recharts/recharts) · evergreen · install once · status: new
- **What:** A chart library for React apps that makes line, bar, pie and area charts from your data.
- **Why for you:** Quick repeat, churn or sales-trend charts inside a small dashboard app.
- **Public why:** The go-to way to add clean charts (progress over time, totals by category) to a React app.
- **Jobs:** analyse data, build an app faster
- **Use when:** show progress over time, need a dashboard chart, users want stats at a glance
- **Pairs with:** apache/echarts
- **First try:** Ask your AI builder to add a line chart of one number your app already tracks. (https://recharts.org)

### [simonw/datasette](https://github.com/simonw/datasette) · evergreen · click and use · status: new
- **What:** Turns a CSV or SQLite file into a browsable, filterable website, with a browser-only version (Datasette Lite) that needs no install.
- **Why for you:** Share a searchable outlet or pincode list with a field team as a link, where they can filter by district without editing the master.
- **Public why:** The simplest way to publish a table so others can search, filter and download it, from a well-known maintainer.
- **Jobs:** analyse data, find data
- **Use when:** sharing a lookup table people can filter, exploring a public CSV by URL, read-only view of master data
- **Pairs with:** dropdevrahul/pincodes-india, sqlitebrowser/sqlitebrowser
- **First try:** Open lite.datasette.io, click Load CSV by URL and paste the raw GitHub link of a public CSV (e.g. the India pincode file), then filter by StateName. (https://lite.datasette.io/)

### [sqlitebrowser/sqlitebrowser](https://github.com/sqlitebrowser/sqlitebrowser) · evergreen · install once · status: new
- **What:** DB Browser for SQLite: a spreadsheet-like desktop app to import CSVs into a small database, browse, filter and join them.
- **Why for you:** Join the outlet master to the visit log or sales file by outlet code when VLOOKUPs across three files get unwieldy.
- **Public why:** A free, well-known way to put several CSVs into one local database and look across them without a server.
- **Jobs:** analyse data
- **Use when:** joining two or three CSVs by a code, keeping one local copy of master data, opening .db files that Claude-built apps save
- **Pairs with:** antonycourtney/tad, motherduckdb/mcp-server-motherduck
- **First try:** Install via winget or the Windows installer, File > Import > Table from CSV for two files, then Browse Data to filter. (https://sqlitebrowser.org/dl/)

## h. Field and retail ops

### [cvat-ai/cvat](https://github.com/cvat-ai/cvat) · evergreen · click and use · status: new
- **What:** CVAT: an online tool for drawing boxes and outlines on photos and video, with optional AI helpers that pre-mark objects for you.
- **Why for you:** Quickest way to count facings or mark own-brand vs competitor packs across a batch of store-audit photos, right in the browser.
- **Public why:** A free online photo and video annotation tool with AI-assisted marking, no install needed.
- **Jobs:** run field audits, analyse data
- **Use when:** counting facings on shelf photos, photo-heavy audit where image is the evidence, video of a store walk-through
- **Pairs with:** HumanSignal/label-studio, qarmin/czkawka
- **First try:** Sign in at app.cvat.ai, create a task with labels 'own brand' and 'competitor', upload 10 shelf photos and box the packs in one. (https://app.cvat.ai)

### [exiftool/exiftool](https://github.com/exiftool/exiftool) · evergreen · install once · status: new
- **What:** ExifTool reads the hidden details stored in photos, such as GPS location, date, time and phone model, and can dump them for a whole folder into one CSV.
- **Why for you:** Claude Code can run it to pull lat-long and timestamp from every audit photo into a CSV, so you can check the photo was taken at the outlet, on the day claimed.
- **Public why:** The reference tool for photo metadata; turns a folder of geotagged photos into a spreadsheet of where and when each was taken.
- **Jobs:** run field audits, map locations
- **Use when:** verifying field photos are genuine, mapping where photos were taken, checking visit dates and times
- **Pairs with:** kobotoolbox/kpi, qarmin/czkawka
- **First try:** Ask Claude Code to install ExifTool and run `exiftool -csv -n -GPSLatitude -GPSLongitude -DateTimeOriginal <photo folder> > photos.csv`, then open the CSV. (https://exiftool.org)

### [getodk/collect](https://github.com/getodk/collect) · evergreen · install once · status: new
- **What:** ODK Collect: the standard Android app field teams use to fill forms offline, capturing GPS, photos, barcodes and signatures, then syncing when back online.
- **Why for you:** The phone app merchandisers or auditors would actually carry for outlet audits; it also works with KoboToolbox forms, so no separate setup.
- **Public why:** A proven offline data-collection app for field teams in places with patchy internet.
- **Jobs:** run field audits, collect consumer voice
- **Use when:** field staff in low-network towns, audit form needs barcode scan plus photo, pilot before buying a paid audit app
- **Pairs with:** kobotoolbox/kpi
- **First try:** Install ODK Collect from Google Play, scan the QR code from a KoboToolbox project (Project > Data collection > Android app), and submit one test outlet entry offline. (https://getodk.org)

### [HumanSignal/label-studio](https://github.com/HumanSignal/label-studio) · evergreen · install once · status: new
- **What:** Label Studio: a browser tool to tag images, text and audio by hand, such as drawing boxes around products in shelf photos or coding review comments by theme.
- **Why for you:** One tool for both jobs you do: box SKUs in store-audit photos and hand-code Reddit or review comments into tension themes.
- **Public why:** A flexible labelling screen for photos and text that runs locally, so data never leaves your laptop.
- **Jobs:** run field audits, collect consumer voice, analyse data
- **Use when:** coding open-ended survey or review text, tagging shelf photos for share-of-shelf, making a small labelled set to test a model
- **Pairs with:** cvat-ai/cvat, kobotoolbox/kpi
- **First try:** Ask Claude Code to run `pip install label-studio` then `label-studio`, open localhost:8080, create a project with the 'Text classification' template and import a CSV of 50 comments. (https://labelstud.io)

### [inventree/InvenTree](https://github.com/inventree/InvenTree) · evergreen · needs setup · status: new
- **What:** An inventory system for tracking stock, parts, locations and suppliers, with a phone app for barcode scanning.
- **Why for you:** A ready stock tracker to study for any outlet or sampling-stock idea.
- **Public why:** Gives a small shop or maker a real stock-tracking system with barcodes and a phone app, instead of a spreadsheet.
- **Jobs:** make it production-ready, run field audits
- **Use when:** tracking stock in a small shop, barcode scanning stock, know when stock runs low
- **Pairs with:** opensourcepos/opensourcepos
- **First try:** Open demo.inventree.org and add a stock item with a location. (https://demo.inventree.org/)

### [kobotoolbox/kpi](https://github.com/kobotoolbox/kpi) · evergreen · click and use · status: new
- **What:** KoboToolbox: build survey forms in the browser, collect answers offline on phones with GPS and photos, and download the results as Excel or CSV.
- **Why for you:** Free hosted way to run a store-audit or sampling-program questionnaire with outlet GPS and shelf photos, landing straight in a CSV you can map.
- **Public why:** A free, hosted field-survey system that works offline on phones and exports clean spreadsheets, with no server to run.
- **Jobs:** run field audits, collect consumer voice
- **Use when:** running a store audit with field staff, door-to-door or in-store consumer survey, need GPS and photo per response
- **Pairs with:** exiftool/exiftool, getodk/collect, qarmin/czkawka
- **First try:** Sign up on the free KoboToolbox server, build a 5-question outlet audit form (outlet name, GPS, shelf photo, stock yes/no), deploy it and fill one entry from your phone's browser. (https://www.kobotoolbox.org)

### [markusfisch/BinaryEye](https://github.com/markusfisch/BinaryEye) · evergreen · install once · status: new
- **What:** Binary Eye: a free, ad-free Android barcode and QR scanner that reads almost any code format and keeps a scan history.
- **Why for you:** A no-ads scanner for quick EAN checks on shelf during store visits or sampling-kit tracking, without a paid app.
- **Public why:** A clean, open-source barcode scanner with no ads or tracking.
- **Jobs:** run field audits
- **Use when:** checking SKU barcodes in a store, tracking sample packs or POSM by code, scanning without ad-filled apps
- **Pairs with:** getodk/collect, openfoodfacts/openfoodfacts-server
- **First try:** Install Binary Eye from Google Play or F-Droid, scan five product barcodes in your kitchen and look at the saved history.

### [opengisch/QField](https://github.com/opengisch/QField) · evergreen · needs setup · status: new
- **What:** QField: a phone app for collecting points on a map in the field, fully offline, with forms and photos attached to each location.
- **Why for you:** Lets a field team walk a beat, see existing outlets from your distributor CSV on the map, and add missed outlets with GPS and photos.
- **Public why:** A map-first offline field app, best when the location itself is the main thing you are recording.
- **Jobs:** run field audits, map locations
- **Use when:** outlet census or beat mapping, marking new outlets on a map, work in areas with no signal
- **Pairs with:** exiftool/exiftool, kobotoolbox/kpi
- **First try:** Install QField from Google Play, open the bundled demo project, add one point with a photo where you stand, and see it on the map. (https://qfield.org)

### [qarmin/czkawka](https://github.com/qarmin/czkawka) · evergreen · install once · status: new
- **What:** Czkawka / Krokiet: a free desktop app that finds duplicate and near-duplicate photos (even resized or watermarked) and broken files in a folder.
- **Why for you:** Catches auditors re-submitting the same shelf photo across outlets, a common fraud check in sampling and store-audit programs.
- **Public why:** A fast, free duplicate and similar-photo finder with a simple window, useful for cleaning any big photo folder.
- **Jobs:** run field audits, automate routine work
- **Use when:** checking audit photos for reuse, cleaning a photo dump before labelling, freeing space in a big photo folder
- **Pairs with:** cvat-ai/cvat, exiftool/exiftool, kobotoolbox/kpi
- **First try:** Download the Krokiet Windows build from the repo's Releases page, point 'Similar images' at a folder of audit photos and review the groups it flags.

## i. Maps and location

### [ACoci86/roughMaps](https://github.com/ACoci86/roughMaps) · new · click and use · status: new
- **What:** A free browser app that redraws any real place from OpenStreetMap as a hand-drawn map in one of 55 looks (watercolour, ink, treasure map, blueprint), with your own pins and routes, ready to download and print.
- **Why for you:** last-bencher runs on school-desk nostalgia: a hand-drawn map of a real school's streets, pinned with the canteen and the bus stop, is a ready level backdrop or share card, made with no code.
- **Public why:** Makes a crafted, hand-drawn map of any real place in minutes, for posters, invitations, game backdrops or a story about a neighbourhood.
- **Jobs:** map locations, make it look good, make games
- **Use when:** I want a map that looks drawn, not like Google Maps, I want to mark a few places or a route on a real street map, I need a map image for a game, poster or post
- **First try:** Open the app, search your old school's street, pick 'Picture book' or 'Chalkboard', drop three pins and download the PNG. (https://roughmaps.pages.dev/app)

### [dropdevrahul/pincodes-india](https://github.com/dropdevrahul/pincodes-india) · evergreen · click and use · status: new
- **What:** A copy of the official India Post pincode directory as one CSV: about 1.57 lakh post offices with pincode, district, state and latitude-longitude.
- **Why for you:** Turn pincode-only retailer or consumer lists into lat-long and district so they can be mapped in kepler.gl or rolled up by state.
- **Public why:** A ready CSV that links every Indian pincode to its district, state and approximate coordinates.
- **Jobs:** map locations, find data
- **Use when:** data has pincodes but no coordinates, rolling up pincodes to district or state, checking which state a pincode is in
- **Pairs with:** keplergl/kepler.gl, simonw/datasette
- **First try:** Download pincode.csv from the repo and open it in Tad or Excel; VLOOKUP your list's pincodes to get District, StateName, Latitude, Longitude.
- **Notes:** Only 8 stars and the data date is unknown, but it is the one file with pincode + district + lat-long. Spot-check against India Post before relying on it.

### [GIScience/ors-map-client](https://github.com/GIScience/ors-map-client) · evergreen · click and use · status: new
- **What:** The public map app for openrouteservice: routes and reachability areas (how far you get in 10 or 20 minutes by car, bike or foot).
- **Why for you:** Draw real drive-time catchments around a store or activation site instead of simple circles, for sampling-radius planning.
- **Public why:** Free drive-time and walk-time areas around any point, which show real catchments better than a radius circle.
- **Jobs:** map locations
- **Use when:** catchment of a store or event, planning a sampling radius, comparing two candidate locations
- **Pairs with:** mapbox/geojson.io, qgis/QGIS
- **First try:** Open maps.openrouteservice.org, switch to the Isochrones (reachability) mode, click a store location, set 10 and 20 minutes by car, and download the result. (https://maps.openrouteservice.org)

### [INDIAPOST-gov/digipin](https://github.com/INDIAPOST-gov/digipin) · evergreen · needs setup · status: new
- **What:** India Post's official code for DIGIPIN, a 10-character address code for every ~4m square in India, worked out from latitude and longitude.
- **Why for you:** Give each audited outlet a precise, government-standard location code that survives renamed shops and messy addresses.
- **Public why:** The official open code behind India's new digital address system, to convert coordinates to DIGIPIN and back.
- **Jobs:** map locations, run field audits
- **Use when:** need a stable outlet location ID, converting field GPS to DIGIPIN, decoding DIGIPINs back to coordinates
- **Pairs with:** dropdevrahul/pincodes-india, keplergl/kepler.gl
- **First try:** Ask Claude Code to clone it, run npm install and npm start, then open localhost:5000/api/digipin/encode?latitude=13.11&longitude=80.20.
- **Notes:** Official India Post code; no hosted converter, so Claude has to run it locally.

### [keplergl/kepler.gl](https://github.com/keplergl/kepler.gl) · evergreen · click and use · status: new
- **What:** A browser map tool: drop in a CSV with latitude and longitude columns and see points, heatmaps and hexagon clusters instantly.
- **Why for you:** Plot every outlet in a sampling or audit programme from its lat-long CSV and see coverage gaps and density by area in minutes.
- **Public why:** The quickest free way to turn a spreadsheet of coordinates into a good-looking, filterable map, with data kept in your browser.
- **Jobs:** map locations, analyse data, make slides and visuals
- **Use when:** outlet CSV has lat-long, showing density or coverage on a slide, filtering points by channel or date
- **Pairs with:** alltheplaces/alltheplaces, dropdevrahul/pincodes-india, gosom/google-maps-scraper
- **First try:** Open kepler.gl/demo, drag in an outlet CSV with latitude/longitude columns, then switch the layer type to Hexbin to see density. (https://kepler.gl/demo)

### [Leaflet/Leaflet](https://github.com/Leaflet/Leaflet) · evergreen · install once · status: new
- **What:** The most popular simple library for putting an interactive map with pins and pop-ups in your app.
- **Why for you:** Plots outlet or store lat-longs on a clickable map inside any small tool.
- **Public why:** Adds a zoomable map with pins and pop-ups to your app in minutes, using free map tiles.
- **Jobs:** map locations, build an app faster
- **Use when:** show places on a map, users pick a location, map of my saved spots
- **Pairs with:** keplergl/kepler.gl, maplibre/maplibre-gl-js
- **First try:** Open the Leaflet quick-start example and change the starting point to your city. (https://leafletjs.com)

### [mapbox/geojson.io](https://github.com/mapbox/geojson.io) · evergreen · click and use · status: new
- **What:** A browser tool to draw shapes on a map, import CSV/KML/Shapefile, edit them and export; rebuilt in 2026 on Placemark.
- **Why for you:** Hand-draw a catchment or beat around a cluster of outlets and export it to use in QGIS or kepler.gl.
- **Public why:** The simplest way to draw or fix map shapes and convert between map file types, all in the browser.
- **Jobs:** map locations
- **Use when:** hand-drawing a territory or catchment, converting KML to GeoJSON, quick look at a map file
- **Pairs with:** keplergl/kepler.gl, mbloch/mapshaper, qgis/QGIS
- **First try:** Open geojson.io, draw a polygon around a neighbourhood, then save it as GeoJSON or KML. (https://geojson.io)

### [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) · evergreen · install once · status: new
- **What:** A free library for smooth, modern-looking maps with 3D tilt, custom styles and lots of points.
- **Why for you:** Better for big point sets, like thousands of outlets, with smooth zooming.
- **Public why:** Use instead of a basic map when you want a sleek, custom-styled map or need to show thousands of points smoothly.
- **Jobs:** map locations, make it look good
- **Use when:** want a stylish custom map, thousands of points on a map, need a free Google Maps alternative
- **Pairs with:** keplergl/kepler.gl, Leaflet/Leaflet
- **First try:** Open the MapLibre examples page and try 'Display a map' with a free style. (https://maplibre.org)

### [mbloch/mapshaper](https://github.com/mbloch/mapshaper) · evergreen · click and use · status: new
- **What:** A browser tool to open, simplify, merge and convert map boundary files (Shapefile, GeoJSON, CSV), with data kept in your browser.
- **Why for you:** Shrink heavy India district boundaries so they load fast in kepler.gl or a Claude-built app, or merge districts into sales zones.
- **Public why:** The standard free way to make boundary files smaller, merge areas, and convert formats without installing GIS software.
- **Jobs:** map locations
- **Use when:** boundary file too heavy for the web, merging districts into territories, Shapefile to GeoJSON
- **Pairs with:** qgis/QGIS, yashveeeeeeer/india-geodata
- **First try:** Open mapshaper.org, drop in the zipped DataMeet district shapefile, click Simplify to about 10%, then Export as GeoJSON. (https://mapshaper.org)

### [qgis/QGIS](https://github.com/qgis/QGIS) · evergreen · install once · status: new
- **What:** The leading free desktop map app: load points and boundaries, tag each point with its district, and draw buffers or territories.
- **Why for you:** Tag each outlet's lat-long with its district and state by overlaying DataMeet boundaries (Join attributes by location), then count outlets per district.
- **Public why:** The free, full-strength mapping desktop app, for when browser tools can't do area tagging, buffers or territory work.
- **Jobs:** map locations, analyse data
- **Use when:** turn coordinates into district/state, draw radius catchments around stores, build sales territories from districts
- **Pairs with:** keplergl/kepler.gl, mbloch/mapshaper
- **First try:** Install the Long Term Release, Layer > Add Delimited Text Layer for your outlet CSV, add a DataMeet district shapefile, then run Join attributes by location. (https://qgis.org/download/)

### [tyrasd/overpass-turbo](https://github.com/tyrasd/overpass-turbo) · evergreen · click and use · status: new
- **What:** A web tool to pull places from OpenStreetMap (all pharmacies, supermarkets, schools in an area) with a plain-words Wizard, and export them.
- **Why for you:** Build an outlet universe for a city (chemists, convenience stores, supermarkets) to compare against the outlets your programme covers.
- **Public why:** Free way to download every mapped shop or place of a type in an area, as a file you can map or count.
- **Jobs:** map locations, find data, study a brand or market
- **Use when:** listing all pharmacies or supermarkets in a city, sizing a store universe, finding white space near your outlets
- **Pairs with:** alltheplaces/alltheplaces, gosom/google-maps-scraper, keplergl/kepler.gl
- **First try:** Open overpass-turbo.eu, click Wizard, type "shop=chemist in Chennai", run, then Export as GeoJSON and drop it into kepler.gl. (https://overpass-turbo.eu)

### [umap-project/umap](https://github.com/umap-project/umap) · evergreen · click and use · status: new
- **What:** Make and share custom maps on OpenStreetMap in the browser: import a CSV of points, colour them, add pop-ups, share a link.
- **Why for you:** Share a live route or outlet map with a field team or agency as one link, with pop-ups showing outlet name and visit status.
- **Public why:** A free, account-light way to make an interactive, shareable map from a list of places.
- **Jobs:** map locations, run field audits
- **Use when:** sending a map link to a field team, annotated map of stores or events, no Google My Maps allowed
- **Pairs with:** keplergl/kepler.gl, mapbox/geojson.io
- **First try:** On umap.openstreetmap.fr click Create a map, use Import data to upload a CSV with lat and lon columns, then share the link. (https://umap.openstreetmap.fr/)

## j. Automate routine work

### [activepieces/activepieces](https://github.com/activepieces/activepieces) · evergreen · install once · status: new
- **What:** A Zapier-style visual builder where you drag steps together to connect apps like Gmail, Sheets, Slack and AI models.
- **Why for you:** A simpler second option next to n8n for the email, Substack and Slack automations, such as posting a weekly outlet-CSV summary to a Slack channel.
- **Public why:** Lets a non-coder join up everyday apps with a drag-and-drop flow builder, either on the hosted version or self-hosted.
- **Jobs:** automate routine work
- **Use when:** a weekly copy-paste task between two apps, n8n feels too technical, sending form replies into a sheet
- **Pairs with:** dgtlmoon/changedetection.io, knadh/listmonk, n8n-io/n8n
- **First try:** Sign up on the hosted cloud and build a flow that turns a new Google Form response into a Slack message. (https://www.activepieces.com)

### [alextselegidis/easyappointments](https://github.com/alextselegidis/easyappointments) · evergreen · install once · status: new
- **What:** A self-hosted booking app: clients pick a service and time slot, with calendar sync and email confirmations.
- **Why for you:** Handy for booking slots for interviews, store visits or consumer sessions.
- **Public why:** Lets customers book appointments with you online, so a small service business or tutor stops booking by chat.
- **Jobs:** automate routine work, build an app faster
- **Use when:** people should book a slot with me, appointment booking for my business, sync bookings with Google Calendar
- **Pairs with:** lukevella/rallly
- **First try:** Try the online demo from the website, then book one test appointment to see the customer flow. (https://easyappointments.org)

### [AutomaApp/automa](https://github.com/AutomaApp/automa) · evergreen · click and use · status: new
- **What:** A browser extension where you chain blocks (click, type, copy table, save to sheet) to automate repetitive web tasks, with a recorder.
- **Why for you:** Automates the repetitive clicking in portals and dashboards, such as pulling the same retailer or panel report every Monday into a CSV.
- **Public why:** Records and replays browser chores like form filling and table copying, with no code and no server.
- **Jobs:** automate routine work, collect consumer voice
- **Use when:** the same website steps every week, copying a web table into Sheets, bulk form filling
- **Pairs with:** getmaxun/maxun, n8n-io/n8n
- **First try:** Install the Chrome extension, click Record, do one routine portal download, then replay it. (https://chrome.google.com/webstore/detail/automa/infppggnoaenmfagbfknfkancpbljcca)

### [baptisteArno/typebot.io](https://github.com/baptisteArno/typebot.io) · evergreen · click and use · status: new
- **What:** A drag-and-drop builder for chat-style forms and conversational bots you can embed on any site.
- **Why for you:** Make a conversational survey or lead form for a consumer-research or sampling sign-up flow.
- **Public why:** Swap a boring form for a friendly chat flow: sign-ups, quizzes, lead capture or a simple FAQ bot, embedded in a few clicks.
- **Jobs:** collect consumer voice, build an app faster, automate routine work
- **Use when:** make my sign-up form feel like a chat, simple chatbot without AI costs, collect leads on my site
- **Pairs with:** langgenius/dify, n8n-io/n8n
- **First try:** Create a free Typebot, build a 5-step flow with a text input and buttons, and copy the embed code. (https://typebot.io)

### [espanso/espanso](https://github.com/espanso/espanso) · evergreen · install once · status: new
- **What:** A text expander that turns short codes like ':sig' into full paragraphs, emails or dates in any app.
- **Why for you:** Saves typing on repeat Outlook replies, distributor follow-ups, Slack updates and standard NotebookLM prompt blocks.
- **Public why:** A private, free text expander that works in every app and cuts down retyping the same phrases.
- **Jobs:** automate routine work
- **Use when:** typing the same email reply again, standard prompts for AI tools, inserting today's date or a signature
- **Pairs with:** microsoft/PowerToys
- **First try:** Install on Windows, then add one shortcut (for example ':fu' to a follow-up email template) to the default match file. (https://espanso.org)

### [ferdium/ferdium-app](https://github.com/ferdium/ferdium-app) · evergreen · install once · status: new
- **What:** One desktop app that holds Slack, WhatsApp, Gmail, Outlook web and other messaging tabs side by side.
- **Why for you:** Keeps work Slack, WhatsApp distributor groups and Substack inbox in one window instead of a dozen browser tabs.
- **Public why:** Puts all your chat and mail web apps into one window with separate workspaces, free and open source.
- **Jobs:** automate routine work
- **Use when:** too many chat tabs open, several Slack or WhatsApp accounts, separating work and personal inboxes
- **First try:** Download the Windows installer from ferdium.org and add Slack, WhatsApp and Outlook as services. (https://ferdium.org)

### [lukevella/rallly](https://github.com/lukevella/rallly) · evergreen · click and use · status: new
- **What:** A Doodle-style poll where people tick the times that work, so a group can agree a meeting slot without long email threads.
- **Why for you:** Quick way to fix times for consumer interviews, panel sessions or agency reviews without chasing replies over email.
- **Public why:** Free, ad-free group scheduling polls with no sign-up needed for people who vote.
- **Jobs:** automate routine work, run field audits
- **Use when:** finding one slot for many people, scheduling consumer interviews, external people with different calendars
- **Pairs with:** formbricks/formbricks
- **First try:** Open rallly.co, create a poll with three time options and share the link with two colleagues. (https://rallly.co)

### [marclou/mailcheap](https://github.com/marclou/mailcheap) · new · click and use · status: new
- **What:** A newsletter app where you pay per email sent rather than per subscriber, with a web page for every issue, imports from Substack and Mailchimp, and a hosted or self-host option.
- **Why for you:** Cheap way to email users of a musings app or a Daily Reader-style digest.
- **Public why:** Lets you send updates to your app's users and grow a mailing list without a monthly per-subscriber bill.
- **Jobs:** automate routine work, make podcasts and content, make it production-ready
- **Use when:** want to email my app's users, adding a signup form for updates, moving off a pricey newsletter tool
- **Pairs with:** sums001/OpenInbox
- **First try:** Sign up for the hosted version, create a newsletter and copy its signup form link. (https://mailcheap.ai)

### [tfeldmann/organize](https://github.com/tfeldmann/organize) · evergreen · needs setup · status: new
- **What:** A file-tidying tool that moves, renames or sorts files by rules you write once, like 'move every PDF in Downloads to Reports'.
- **Why for you:** Keeps incoming CSVs, decks and DRHP PDFs sorted into project folders without manual dragging.
- **Public why:** Rule-based folder cleaning; an AI assistant can write the short rules file for you.
- **Jobs:** automate routine work
- **Use when:** Downloads folder is a mess, renaming files in bulk, sorting reports by type or date
- **Pairs with:** microsoft/PowerToys
- **First try:** Ask Claude Code to install organize-tool and write one rule moving PDFs from Downloads to a Reports folder, then run a simulation.

## k. Make content

### [ad-aures/castopod](https://github.com/ad-aures/castopod) · evergreen · needs setup · status: new
- **What:** A self-hosted podcast hosting platform that publishes your episodes and RSS feed, with listener stats and fediverse comments.
- **Why for you:** A place to host NotebookLM-made episodes with your own feed and stats.
- **Public why:** Host your own podcast with a proper RSS feed for Apple and Spotify, plus listener stats, without a paid host. The GitHub repo is a read-only mirror of code.castopod.org.
- **Jobs:** make podcasts and content, make it production-ready
- **Use when:** I have episodes to publish, need a podcast RSS feed, leave a paid podcast host
- **Pairs with:** audacity/audacity, souzatharsis/podcastfy
- **First try:** Read the install guide on castopod.org and pick a one-click host or Docker. (https://castopod.org)
- **Notes:** The GitHub repo is a read-only mirror of code.castopod.org.

### [audacity/audacity](https://github.com/audacity/audacity) · evergreen · install once · status: new
- **What:** Free audio recorder and editor for cutting, cleaning up noise and levelling voice recordings.
- **Why for you:** Cleans up NotebookLM podcast outputs: trims intros, joins segments and evens out volume before publishing.
- **Public why:** The standard free audio editor for podcasts and voice recordings.
- **Jobs:** make podcasts and content
- **Use when:** editing a podcast episode, removing background noise, joining audio clips
- **Pairs with:** Anjok07/ultimatevocalremovergui, remsky/Kokoro-FastAPI, souzatharsis/podcastfy
- **First try:** Install, open an MP3, select a silent patch, run Noise Reduction and export. (https://www.audacityteam.org)

### [CapSoftware/Cap](https://github.com/CapSoftware/Cap) · evergreen · install once · status: new
- **What:** A Loom-style screen recorder that records, trims and gives you a shareable link in a few clicks.
- **Why for you:** Fast way to send a 2-minute deck or dashboard walkthrough to colleagues instead of a long email.
- **Public why:** A simple open-source Loom alternative for quick recorded explainers with share links.
- **Jobs:** make podcasts and content, automate routine work
- **Use when:** a quick walkthrough video, async updates instead of a meeting, sharing a demo link
- **Pairs with:** NickeManarin/ScreenToGif, obsproject/obs-studio
- **First try:** Download the Windows app from cap.so, record a one-minute walkthrough of a deck and copy the link. (https://cap.so)

### [hajdu-patrik/clippy](https://github.com/hajdu-patrik/clippy) · new · needs setup · status: new
- **What:** A free local app that turns a long video, podcast or stream into vertical 9:16 clips with word-by-word captions, then lets you edit clips by chatting.
- **Why for you:** Your podcasts (The Missing Variable, No Fluff Marketing) can become Shorts and Reels without a paid clipper; it runs on Windows with a one-step installer.
- **Public why:** Free, private alternative to paid AI clippers: long videos in, captioned short clips out, on your own computer.
- **Jobs:** make podcasts and content
- **Use when:** I want Shorts or Reels from a long video, I don't want to pay for an AI clipper, I want captions burned into clips
- **First try:** Run the Windows install script, paste one podcast link and see which three moments it picks. (https://clippyai.vercel.app)

### [HamSanders/soundbox](https://github.com/HamSanders/soundbox) · new · install once · status: new
- **What:** Mirli: a free desktop app that makes sound effects, music with lyrics, text-to-speech and voice clones on your own computer, with no account or credits.
- **Why for you:** Game SFX for last-bencher and voices for frontrow personas, offline.
- **Public why:** Adds sound to a silent game or app (clicks, ambience, music, voiced lines) for free, without paying per sound.
- **Jobs:** make games, make podcasts and content, use open AI models
- **Use when:** my game has no sound, need button and UI sounds, want a voice for my app
- **Pairs with:** Sunghwan0112/spritecast
- **First try:** Install it, type a short sound description (e.g. 'wooden desk drawer slam, small room') and export the WAV. (https://mirli.app/)

### [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) · evergreen · install once · status: new
- **What:** Type a topic and it writes a script, adds voiceover, stock footage, subtitles and music to make a short vertical video.
- **Why for you:** Fast drafts of shorts that turn a Substack Note or podcast idea into a reel to test.
- **Public why:** A popular one-click short-video generator with a web page and a Windows download.
- **Jobs:** make podcasts and content, try AI apps
- **Use when:** a quick reel draft from a topic, testing short-video ideas, stock-footage explainers
- **Pairs with:** mltframework/shotcut, SubtitleEdit/subtitleedit
- **First try:** Download the Windows ZIP, run MoneyPrinterTurbo.exe, add an AI API key and a free Pexels key, and make one 30-second video.
- **Notes:** Needs an LLM API key and setup; good for seeing how faceless short videos are made.

### [joeseesun/subcast](https://github.com/joeseesun/subcast) · new · click and use · status: new
- **What:** A desktop app that subscribes to YouTube channels and podcast feeds, transcribes episodes on your own PC when there are no captions, and gives you an AI summary, a timeline and Q&A where every answer links back to the exact second.
- **Why for you:** Your podcast tier is 90-odd 20VC and Senra transcripts you search but never re-listen to; SubCast subscribes to those shows and lets you ask an episode a question and jump straight to the quote.
- **Public why:** Turns a three-hour podcast or YouTube interview into something you can skim, question and quote, with timestamps, instead of listening end to end.
- **Jobs:** make podcasts and content, try AI apps
- **Use when:** I want the key points of a long podcast without listening to all of it, I want to quote an interview with the exact timestamp, I follow several YouTube channels and podcasts and want them in one place
- **First try:** Install the Windows build (SmartScreen will warn, it isn't code-signed yet), switch the interface to English, paste one 20VC episode link and ask it for the three strongest claims with timestamps. (https://subcast.qiaomu.ai)

### [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) · new · install once · status: new
- **What:** Breaks any video down shot by shot: whether each shot was filmed, AI-generated or coded, how it was made, and a plan to remake it, as a readable report.
- **Why for you:** Ad teardowns for FMCG launches: feed it a competitor's TikTok or TV spot and get the shot structure, hook and a remake plan for your own product.
- **Public why:** Learn exactly how a winning ad or viral video was built, shot by shot, and get a plan to remake it for your own product.
- **Jobs:** make podcasts and content, study a brand or market
- **Use when:** I want to understand why an ad works, I want to remake a video style for my product, I want to know if a video is AI-generated
- **First try:** Ask your AI builder to install it and break down one 30-second ad you admire; open the report.html. (https://www.reavideo.ai/)

### [mifi/lossless-cut](https://github.com/mifi/lossless-cut) · evergreen · install once · status: new
- **What:** Cuts and trims video or audio files instantly without re-encoding, so quality stays the same and exports take seconds.
- **Why for you:** Quickly cuts the best minute out of a long podcast recording or consumer interview video.
- **Public why:** The fastest free way to trim long video or audio files without losing quality.
- **Jobs:** make podcasts and content
- **Use when:** trimming a long recording, pulling a clip from an interview, removing dead air at start and end
- **Pairs with:** audacity/audacity, mltframework/shotcut
- **First try:** Download the Windows build, open a long video, mark a start and end, and export the segment. (https://mifi.no/losslesscut/)

### [mltframework/shotcut](https://github.com/mltframework/shotcut) · evergreen · install once · status: new
- **What:** A free video editor for cutting clips, adding titles, music and transitions on a timeline.
- **Why for you:** Edits short promo clips for the Musings games and podcast teasers without a paid editor.
- **Public why:** A capable, free, cross-platform video editor that is lighter to learn than pro tools.
- **Jobs:** make podcasts and content
- **Use when:** editing a short video, adding titles and music, combining several clips
- **Pairs with:** mifi/lossless-cut, obsproject/obs-studio, SubtitleEdit/subtitleedit
- **First try:** Install, drop one recording on the timeline, split it, add a text title and export for YouTube. (https://www.shotcut.org)

### [obsproject/obs-studio](https://github.com/obsproject/obs-studio) · evergreen · install once · status: new
- **What:** Free screen and camera recorder and live-streaming app with scenes, overlays and audio mixing.
- **Why for you:** Records polished app and game walkthroughs of the Musings projects, or a video version of a podcast episode.
- **Public why:** The standard free tool for recording your screen and camera at good quality.
- **Jobs:** make podcasts and content
- **Use when:** a long or multi-source recording, screen plus webcam layouts, live streaming
- **Pairs with:** audacity/audacity, CapSoftware/Cap, mltframework/shotcut
- **First try:** Install, run the auto-configuration wizard, add a Display Capture source and record 30 seconds. (https://obsproject.com)

### [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) · evergreen · install once · status: new
- **What:** Runs the small, natural-sounding Kokoro voice model on your own computer, with a web page to type text and get audio.
- **Why for you:** Free local voiceovers for podcast intros, game narration in last-bencher, or comedy persona voices in frontrow.
- **Public why:** Good-quality text-to-speech on your own machine with a simple web page, no per-minute cost.
- **Jobs:** make podcasts and content, make games
- **Use when:** a voiceover without paying per minute, narration for a game or video, private text-to-speech
- **Pairs with:** audacity/audacity, pinokiocomputer/pinokio, souzatharsis/podcastfy
- **First try:** Ask Claude Code to run the CPU Docker image (or start-cpu.ps1), then open localhost:8880/web and type a line.

### [souzatharsis/podcastfy](https://github.com/souzatharsis/podcastfy) · evergreen · install once · status: new
- **What:** Turns websites, PDFs, YouTube videos or text into a two-voice, podcast-style audio conversation, in many languages.
- **Why for you:** An open alternative to NotebookLM for the podcast scripts, with control over voices, length and tone.
- **Public why:** An open-source NotebookLM-style podcast maker with a web demo and a simple install.
- **Jobs:** make podcasts and content, try AI apps
- **Use when:** turning a report into audio, NotebookLM voices feel limiting, multilingual audio summaries
- **Pairs with:** audacity/audacity, lfnovo/open-notebook, remsky/Kokoro-FastAPI
- **First try:** Open the web demo, paste the link to one article and generate a short conversation. (https://openpod.fly.dev)

### [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) · evergreen · install once · status: new
- **What:** A subtitle editor that creates captions from audio, lets you fix timing and wording, and exports to any subtitle format.
- **Why for you:** Adds clean captions to short videos and podcast clips before posting to Substack or LinkedIn.
- **Public why:** The standard free tool for making and fixing subtitles, including auto-captions from speech.
- **Jobs:** make podcasts and content
- **Use when:** captions for a short video, fixing auto-caption errors, converting subtitle formats
- **Pairs with:** chidiwilliams/buzz, jianchang512/pyvideotrans, mltframework/shotcut
- **First try:** Install, open a short video, run Video > Audio to text (Whisper) and export an .srt file. (https://www.nikse.dk/subtitleedit)

### [TryGhost/Ghost](https://github.com/TryGhost/Ghost) · evergreen · needs setup · status: new
- **What:** A publishing platform for a blog plus email newsletter with free and paid members.
- **Why for you:** A self-owned home for the blog, Medium and podcast archive if Substack ever feels limiting.
- **Public why:** The main open-source alternative to Substack for publishing articles and newsletters you own.
- **Jobs:** make podcasts and content, automate routine work
- **Use when:** a newsletter on your own domain, paid memberships, moving off Substack
- **Pairs with:** gitroomhq/postiz-app, knadh/listmonk
- **First try:** Start a free trial on Ghost(Pro) and publish one post as a newsletter to yourself. (https://ghost.org)

## l. Extend Claude

### [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · evergreen · install once · status: new
- **What:** Anthropic's own plugins that set Claude up for job roles: marketing, sales, finance, data, product, legal, productivity.
- **Why for you:** The marketing and data plugins give ready workflows for campaign briefs and cohort or repeat analyses, a good base to copy into your own skills.
- **Public why:** Official, non-coding plugins that make Claude behave like a role-specific helper out of the box.
- **Jobs:** extend Claude, analyse data, automate routine work
- **Use when:** want role-ready Claude workflows, learning how good plugins are written, setting up Claude for a team
- **Pairs with:** anthropics/skills, hesreallyhim/awesome-claude-code
- **First try:** Run: claude plugin marketplace add anthropics/knowledge-work-plugins, then claude plugin install marketing@knowledge-work-plugins and try its slash commands. (https://claude.com/plugins)

### [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) · evergreen · install once · status: new
- **What:** A connector that lets Claude search the web, turn pages into clean text and crawl whole sites into structured data.
- **Why for you:** Pull a competitor's full product range or store-locator pages into a table for a category map; free hosted tier is limited, full use needs a paid key.
- **Public why:** Gives Claude reliable web-to-data tools when a single page fetch is not enough.
- **Jobs:** extend Claude, find data, study a brand or market
- **Use when:** need a whole site, not one page, turning listings into a spreadsheet, web search inside Claude
- **Pairs with:** getmaxun/maxun, microsoft/playwright-mcp
- **First try:** Get a Firecrawl API key, add npx -y firecrawl-mcp with FIRECRAWL_API_KEY set, and ask Claude to scrape one brand's product listing into a table. (https://firecrawl.dev)
- **Notes:** Needs a Firecrawl API key; paid credits beyond the free tier.

### [haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server) · evergreen · install once · status: new
- **What:** A connector that lets Claude create, read and edit Excel files, including formulas, charts and pivot tables, without Excel installed.
- **Why for you:** Have Claude build pivot summaries and charts straight into your outlet, sampling and panel workbooks instead of pasting tables back and forth.
- **Public why:** Lets Claude work inside real .xlsx files, which is where most business data lives.
- **Jobs:** extend Claude, analyse data
- **Use when:** turning a raw CSV into a formatted workbook, adding pivots or charts to an existing file, repeat monthly reports
- **Pairs with:** modelcontextprotocol/servers
- **First try:** Ask Claude Code to add it with: uvx excel-mcp-server stdio --allow-dir "D:\your-workbooks", then ask for a pivot of sales by state in one file.

### [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) · evergreen · click and use · status: new
- **What:** The biggest curated list of Claude Code skills, plugins, status lines, guides and tools, with sections for research, writing and creative work.
- **Why for you:** Browse the Research, Writing and Creative Media sections for skills to try next; skip the coding-heavy parts.
- **Public why:** One maintained place to discover what others have built for Claude Code.
- **Jobs:** extend Claude
- **Use when:** looking for a skill before writing one, weekly browse for new Claude add-ons
- **Pairs with:** anthropics/knowledge-work-plugins, ComposioHQ/awesome-claude-skills
- **First try:** Open the README, jump to the Research and Writing sections, and pick one skill to install.

### [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) · evergreen · install once · status: new
- **What:** A connector that lets Claude open and use a real web browser: click, type, read pages and fill forms.
- **Why for you:** Lets Claude walk a brand's D2C site, a quick-commerce listing or a competitor's launch page and report back, without you clicking through.
- **Public why:** Gives Claude hands in a browser, so it can check sites and test your own app pages for you.
- **Jobs:** extend Claude, study a brand or market, build an app faster
- **Use when:** checking how your own app looks and works, reading pages that need clicks to reveal content, quick competitor site walk-through
- **Pairs with:** firecrawl/firecrawl-mcp-server, modelcontextprotocol/servers
- **First try:** Run: claude mcp add playwright npx @playwright/mcp@latest, then ask Claude to open a brand's product page and list the claims on it.

### [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) · evergreen · install once · status: new
- **What:** The official set of sample connectors that let Claude read your files, fetch web pages, remember things and tell the time.
- **Why for you:** The Filesystem connector lets Claude Desktop open your outlet and distributor CSVs and audit folders directly, with no copy-paste.
- **Public why:** The reference place to start with connectors: small, official, and the pattern every other connector copies.
- **Jobs:** extend Claude, automate routine work
- **Use when:** Claude needs to see a folder on your PC, first connector you ever add, Claude should fetch a page as clean text
- **Pairs with:** haris-musa/excel-mcp-server, microsoft/playwright-mcp
- **First try:** In Claude Code run: claude mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem "D:\your-folder", then ask Claude to list and summarise the files. (https://modelcontextprotocol.io)

### [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) · evergreen · install once · status: new
- **What:** A Claude skill that searches Reddit, YouTube, X, Hacker News and more for the last 30 days on any topic and writes one cited brief.
- **Why for you:** A quick social-listening pulse on a category or launch (say, a new shampoo claim) before a brief or a Daily Reader item; Reddit works with no key.
- **Public why:** Turns 'what are people saying about X this month' into one ranked, sourced summary.
- **Jobs:** extend Claude, collect consumer voice, study a brand or market
- **Use when:** fresh pulse on a trend or launch, prepping a news digest, checking if buzz is real before an idea review
- **Pairs with:** digitalmethodsinitiative/4cat, egbertbouman/youtube-comment-downloader
- **First try:** In Claude Code: /plugin marketplace add mvanhorn/last30days-skill, then /plugin install last30days, then ask for the last 30 days on 'protein snacks India'.

### [punkpeye/awesome-remote-mcp-servers](https://github.com/punkpeye/awesome-remote-mcp-servers) · new · click and use · status: new
- **What:** A curated list of hosted connectors (remote MCP servers) your AI tool can plug into with just a URL and sign-in, nothing to install.
- **Why for you:** Find no-install connectors to try in Claude sessions.
- **Public why:** Lets your AI builder talk to services you already use (docs, databases, payments, analytics) by pasting a link, no setup.
- **Jobs:** extend Claude
- **Use when:** want my AI to read my other tools, connect a service without installing, looking for a connector
- **Pairs with:** punkpeye/awesome-mcp-servers
- **First try:** Search the list for a service you already use and follow its 'how to connect' step. (https://glama.ai/mcp/connectors)

### [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) · evergreen · needs setup · status: new
- **What:** A connector that gives Claude access to Gmail, Drive, Docs, Sheets, Slides, Calendar, Forms and Tasks.
- **Why for you:** Automate inbox triage, pull survey Forms results into Sheets and draft emails for your newsletter and podcast workflow.
- **Public why:** The fullest open connector for Google's office apps, so Claude can act across mail, files and calendar.
- **Jobs:** extend Claude, automate routine work
- **Use when:** Claude should read or draft Gmail, moving data between Forms, Sheets and Docs, calendar-based routines
- **Pairs with:** knadh/listmonk, n8n-io/n8n
- **First try:** Create a Google OAuth client in Google Cloud Console (desktop app), then have Claude Code run uvx workspace-mcp and connect it; ask for your unread mail summary.

## m. Make it production-ready

### [altcha-org/altcha](https://github.com/altcha-org/altcha) · evergreen · install once · status: new
- **What:** A free, privacy-friendly 'I'm not a robot' check for your forms that blocks spam bots without picture puzzles or tracking.
- **Why for you:** Stops bot spam on survey or sign-up forms without Google reCAPTCHA.
- **Public why:** Stops spam sign-ups and junk form entries with a light check: no Google tracking and no annoying picture puzzles.
- **Jobs:** make it production-ready
- **Use when:** my sign-up form gets spam, bots fill my contact form, want a captcha without tracking
- **Pairs with:** better-auth/better-auth
- **First try:** Try the widget on altcha.org, then ask your AI builder to add it to one form. (https://altcha.org)

### [arthelokyo/astrowind](https://github.com/arthelokyo/astrowind) · evergreen · install once · status: new
- **What:** A free website template with landing, pricing, about and blog pages already built, fast and SEO-ready.
- **Why for you:** Quick launch page for a musing so friends and testers see a real product page.
- **Public why:** Give your app a proper home page with features, pricing and sign-up sections in an afternoon.
- **Jobs:** make it production-ready, make it look good
- **Use when:** my app needs a landing page, I want a pricing page, I need a site to share my app
- **Pairs with:** decaporg/decap-cms, PaulleDemon/awesome-landing-pages
- **First try:** Click the deploy button in the README to get your own copy live on Vercel or Netlify, then change the headline. (https://astrowind.vercel.app)

### [better-auth/better-auth](https://github.com/better-auth/better-auth) · evergreen · install once · status: new
- **What:** A sign-in library that adds email and password, Google login, magic links and two-step login, keeping users in your own database.
- **Why for you:** Adds proper logins to any small tool without paying for a sign-in service.
- **Public why:** Gives your app real accounts (sign up, log in, Google sign-in, password reset) without a paid sign-in service.
- **Jobs:** make it production-ready
- **Use when:** friends need their own accounts, add Google sign-in, keep each person's data private
- **Pairs with:** resend/react-email, supabase/supabase
- **First try:** Ask your AI builder to add email and Google sign-in following the Better Auth quick start. (https://better-auth.com)

### [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy) · evergreen · click and use · status: new
- **What:** A simple free service that sends push notifications to your phone or computer with one web request.
- **Why for you:** Simplest way to get a phone ping when a script, export or digest finishes.
- **Public why:** The easiest way to get push alerts on your phone from your app (new sign-up, error, finished job) with no account needed.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** want a phone alert when something happens, push notifications without building a phone app, alert me when a task finishes
- **Pairs with:** louislam/uptime-kuma, triggerdotdev/trigger.dev
- **First try:** Install the ntfy phone app, subscribe to a topic name, then send a test message to it from ntfy.sh. (https://ntfy.sh)

### [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) · evergreen · install once · status: new
- **What:** An open-source customer support inbox with a chat bubble for your site, plus email and WhatsApp messages in one place.
- **Why for you:** Lets panel members or retailers reach you from inside an app, including over WhatsApp.
- **Public why:** Users can message you from a chat bubble in your app, and you answer from one inbox.
- **Jobs:** make it production-ready, collect consumer voice
- **Use when:** users need a way to contact me, I want a chat bubble on my site, support messages are scattered
- **First try:** Sign up for Chatwoot Cloud, create a website inbox and paste the chat widget snippet into your site. (https://www.chatwoot.com)

### [colyseus/colyseus](https://github.com/colyseus/colyseus) · evergreen · install once · status: new
- **What:** A multiplayer game server for JavaScript that keeps players in a room in sync, with clients for web, Unity, Godot and more.
- **Why for you:** Could turn last-bencher into a play-with-friends classroom game.
- **Public why:** Adds real-time multiplayer rooms to your small game so friends can play together, with matchmaking and shared game state.
- **Jobs:** make games, build an app faster
- **Use when:** my game should be multiplayer, friends join the same room, real-time party game
- **Pairs with:** heroiclabs/nakama
- **First try:** Run npm create colyseus-app@latest, start it, and open the example room in two browser tabs. (https://docs.colyseus.io/)

### [coollabsio/coolify](https://github.com/coollabsio/coolify) · evergreen · needs setup · status: new
- **What:** A self-hosted alternative to Vercel and Heroku: put it on one cheap server and deploy apps, databases and tools from a web dashboard.
- **Why for you:** Runs your musings plus tools like n8n or Umami on one low-cost server you control.
- **Public why:** Host your app, its database and side tools on one cheap server with a click-based dashboard, no DevOps.
- **Jobs:** make it production-ready
- **Use when:** free hosting limits are too tight, I want to host my app myself, I want my tools on one server
- **Pairs with:** n8n-io/n8n, supabase/supabase, umami-software/umami
- **First try:** Rent a small VPS, run the one-line Coolify install command from coolify.io and open the dashboard. (https://coolify.io)

### [cosinekitty/astronomy](https://github.com/cosinekitty/astronomy) · evergreen · install once · status: new
- **What:** A small, accurate library that calculates where the Sun, Moon and planets are, plus moon phases, sunrise and sunset, and eclipses.
- **Why for you:** A permissive (MIT) base for sky or moon-phase features in a small game or app.
- **Public why:** Lets your app show moon phases, sunrise times, planet positions or eclipse dates with a permissive licence and no paid service.
- **Jobs:** build an app faster
- **Use when:** showing moon phase or sunrise, a stargazing or sky app, an astrology app that must avoid AGPL
- **Pairs with:** AstroDraw/AstroChart, g-battaglia/kerykeion
- **First try:** npm install astronomy-engine and print tonight's moon phase and sunrise for your city.
- **Notes:** Finished library, last updated Jan 2025; still the permissive (MIT) choice for astronomy maths.

### [decaporg/decap-cms](https://github.com/decaporg/decap-cms) · evergreen · install once · status: new
- **What:** A free content editor added to a static website so you can write and edit pages and posts in a browser, no server needed.
- **Why for you:** Lets you or a teammate update a musing's site or a reading list without touching code.
- **Public why:** Edit your site's text, blog posts and images from a simple admin page instead of asking an AI to change code each time.
- **Jobs:** make it production-ready, make podcasts and content
- **Use when:** I want to edit my site without code, someone else will update the content, I need a blog admin page
- **Pairs with:** arthelokyo/astrowind, satnaing/astro-paper
- **First try:** Deploy the Decap starter template from decapcms.org to Netlify and log in at /admin to edit a page. (https://decapcms.org)

### [diegomura/react-pdf](https://github.com/diegomura/react-pdf) · evergreen · install once · status: new
- **What:** A library that creates nicely laid-out PDF files (invoices, certificates, reports) from inside your app.
- **Why for you:** Turns survey or audit results into a downloadable PDF report.
- **Public why:** Adds a 'Download as PDF' button that produces a clean, designed document like a receipt, certificate or report.
- **Jobs:** build an app faster, make slides and visuals
- **Use when:** users want to download a report, need invoices or certificates, print-ready summary of results
- **Pairs with:** lovell/sharp
- **First try:** Try the live playground on react-pdf.org and edit the sample document. (https://react-pdf.org)

### [duplicati/duplicati](https://github.com/duplicati/duplicati) · evergreen · install once · status: new
- **What:** A free backup app with a simple screen that saves encrypted copies of your files to Google Drive, OneDrive, S3 and more on a schedule.
- **Why for you:** Scheduled, encrypted backups of project folders and outlet/panel CSVs to OneDrive or Drive, set once and forgotten.
- **Public why:** Automatically back up your app's database exports and files to cloud storage you already have.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** what if I lose my data, back up my database, nightly backups
- **First try:** Install Duplicati, add a backup job for one project folder to Google Drive or OneDrive, and run it once. (https://duplicati.com)

### [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything) · new · install once · status: new
- **What:** A one-command security check that finds leaked keys, unsafe code, risky settings and outdated packages in your project, with the line, the reason and the fix for each.
- **Why for you:** Safety check before pushing any musings repo to public GitHub.
- **Public why:** Catches the mistakes AI builders often make, like API keys left in the code, before strangers find them.
- **Jobs:** make it production-ready
- **Use when:** before making my repo public, before launching, worried about leaked keys
- **Pairs with:** mikehasa/golive-skill
- **First try:** Run the check once on your project folder and read the high and critical findings.

### [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) · evergreen · needs setup · status: new
- **What:** A self-hosted personal finance manager for tracking spending, budgets, categories and reports.
- **Why for you:** Reference for budgets and spend reports if a money-tracking musing comes up.
- **Public why:** Run it for your own money, or study how budgets, categories, recurring bills and reports should work in a finance app.
- **Jobs:** build an app faster, analyse data
- **Use when:** building a budget or expense app, need a reference for money reports
- **Pairs with:** actualbudget/actual
- **First try:** Open demo.firefly-iii.org and add a budget and three transactions to see the reports. (https://demo.firefly-iii.org/)

### [fullcalendar/fullcalendar](https://github.com/fullcalendar/fullcalendar) · evergreen · install once · status: new
- **What:** A full calendar view (month, week, day) with drag-and-drop events for your app.
- **Why for you:** Calendar view for scheduling visits, posts or episodes.
- **Public why:** Adds a real calendar screen where users see their events, bookings or habits and drag them around.
- **Jobs:** build an app faster
- **Use when:** show items on a calendar, users book or schedule things, drag events to new dates
- **Pairs with:** triggerdotdev/trigger.dev
- **First try:** Open the FullCalendar demos and drag an event to a new day in month view. (https://fullcalendar.io)

### [getsentry/sentry](https://github.com/getsentry/sentry) · evergreen · install once · status: new
- **What:** Catches errors your users hit, with the exact screen and line, and emails you; use the free hosted plan rather than running it yourself.
- **Why for you:** When a friend says 'notice-period crashed', you see what broke and where instead of guessing.
- **Public why:** See the bugs real users hit, even ones they never report, so you can fix them fast.
- **Jobs:** make it production-ready
- **Use when:** users say it broke but I can't reproduce it, I want to know when my app throws errors, blank screen reports
- **Pairs with:** PostHog/posthog
- **First try:** Sign up for Sentry's free plan, pick your app's framework, and have your AI builder paste in the setup snippet; trigger a test error. (https://sentry.io)
- **Notes:** Use the free hosted plan; self-hosting is heavy.

### [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) · evergreen · install once · status: new
- **What:** Scans your project for passwords and API keys that were accidentally saved into the code.
- **Why for you:** Musings get pushed to public GitHub; this catches a pasted API key before a stranger finds it.
- **Public why:** Before you make your repo public, make sure no secret keys are sitting in it where anyone can copy them.
- **Jobs:** make it production-ready
- **Use when:** before making my repo public, I may have pasted an API key, someone used my key
- **Pairs with:** zaproxy/zaproxy
- **First try:** Ask your AI builder to install gitleaks and run it on your project folder, then read the list of findings.

### [GoogleChromeLabs/squoosh](https://github.com/GoogleChromeLabs/squoosh) · evergreen · click and use · status: new
- **What:** A free browser tool that shrinks images a lot without visible quality loss, all on your own computer.
- **Why for you:** Shrinks heavy game art and screenshots so musings load fast on Indian mobile data.
- **Public why:** Big images are the top reason hobby sites are slow; shrink them in your browser in seconds.
- **Jobs:** make it production-ready, make it look good
- **Use when:** my site is slow, images are huge, speed score is low
- **Pairs with:** harlan-zw/unlighthouse
- **First try:** Drop your largest image into squoosh.app, choose WebP, and compare the before and after size. (https://squoosh.app)

### [gorse-io/gorse](https://github.com/gorse-io/gorse) · evergreen · needs setup · status: new
- **What:** A ready recommendation engine: feed it your users, items and likes, and it returns 'you might also like' lists for each person.
- **Why for you:** Could rank ideas or readings for each user in a hobby app without writing any maths.
- **Public why:** Gives your app real 'recommended for you' and 'similar items' lists without building a recommender yourself.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** my app needs 'you might also like', matching people or items, showing a personal feed
- **Pairs with:** supabase/supabase
- **First try:** Open the playground at play.gorse.io and look at how items, users and feedback turn into recommendations. (https://play.gorse.io/)

### [harlan-zw/unlighthouse](https://github.com/harlan-zw/unlighthouse) · evergreen · install once · status: new
- **What:** Runs Google's speed, SEO and accessibility check on every page of your site at once and shows the scores in a clean dashboard.
- **Why for you:** One scan shows which musing pages are slow or invisible to Google before you share them.
- **Public why:** Check your whole site for speed, SEO and accessibility problems in one go, not one page at a time.
- **Jobs:** make it production-ready
- **Use when:** my site feels slow, I want to show up on Google, checking before launch
- **Pairs with:** GoogleChromeLabs/squoosh, StJudeWasHere/seonaut
- **First try:** Run npx unlighthouse --site https://your-site.com and open the dashboard it launches to see the worst pages first. (https://unlighthouse.dev)

### [healthchecks/healthchecks](https://github.com/healthchecks/healthchecks) · evergreen · click and use · status: new
- **What:** Watches your scheduled jobs and emails you when one quietly stops running.
- **Why for you:** Guards scheduled runs like The Daily Reader digest and Substack/Slack automations: if a weekday run silently skips, you hear about it.
- **Public why:** If your app sends a daily email or runs a nightly job, this tells you the day it silently stops.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** my daily email didn't go out, a scheduled task stopped and nobody noticed, I run nightly jobs
- **Pairs with:** louislam/uptime-kuma, n8n-io/n8n
- **First try:** Make a free healthchecks.io account, create a check with a daily schedule, and paste its ping URL at the end of one scheduled job. (https://healthchecks.io)

### [heroiclabs/nakama](https://github.com/heroiclabs/nakama) · evergreen · needs setup · status: new
- **What:** A ready game backend with player accounts, leaderboards, tournaments, chat, friends and matchmaking.
- **Why for you:** Leaderboards and accounts for a game like last-bencher without building them.
- **Public why:** Gives your game the social parts players expect (scores, leaderboards, friends, chat) in one server instead of building each one.
- **Jobs:** make games, make it production-ready
- **Use when:** my game needs a leaderboard, player accounts and friends, weekly tournaments
- **Pairs with:** colyseus/colyseus
- **First try:** Run Nakama with its docker-compose file and open the developer console in the browser. (https://heroiclabs.com/docs)

### [instantdb/instant](https://github.com/instantdb/instant) · evergreen · install once · status: new
- **What:** A ready backend where your app's data updates live on every phone and laptop at once, with sign-in and offline support built in.
- **Why for you:** Lets a quick app prototype share live data across a team without building a server.
- **Public why:** Turns a single-device hobby app into one friends can use together, with changes showing up instantly for everyone.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** friends should see each other's updates live, app data is stuck in one browser, want sync without running a server
- **Pairs with:** better-auth/better-auth, ueberdosis/tiptap
- **First try:** Create a free app on instantdb.com and copy the app ID into your project. (https://www.instantdb.com)

### [JonasHiltl/openchangelog](https://github.com/JonasHiltl/openchangelog) · evergreen · needs setup · status: new
- **What:** Turns a folder of simple Markdown notes into a tidy 'What's new' changelog page for your app.
- **Why for you:** Shows friends what changed in each musing release without writing a blog.
- **Public why:** Show users what you've improved with a clean changelog page, written as simple notes.
- **Jobs:** make it production-ready
- **Use when:** users ask what's new, I ship updates often, I want my app to look maintained
- **Pairs with:** getfider/fider
- **First try:** Look at the demo on openchangelog.com, then write your first release note as a Markdown file in a changelog folder. (https://openchangelog.com)

### [kozakdenys/qr-code-styling](https://github.com/kozakdenys/qr-code-styling) · evergreen · install once · status: new
- **What:** A library that makes good-looking QR codes with your logo, colours and rounded dots, downloadable as images.
- **Why for you:** Branded QR codes for sampling cards, events or a podcast page.
- **Public why:** Lets your app create branded QR codes (with logo and colours) for sharing a page, invite or ticket.
- **Jobs:** build an app faster, make it look good
- **Use when:** share my app with a QR code, make tickets or invites, want a QR with my logo
- **Pairs with:** dubinc/dub.link
- **First try:** Design a QR code with your logo on qr-code-styling.com and download it. (https://qr-code-styling.com)

### [logto-io/logto](https://github.com/logto-io/logto) · evergreen · install once · status: new
- **What:** A sign-in service with ready-made login pages, Google/email log-in and a dashboard to manage users, hosted free or self-hosted.
- **Why for you:** Adds proper log-ins to a panel or retailer-facing tool without building login screens yourself.
- **Public why:** Your users get a polished, safe login page with Google or email sign-in, and you never handle passwords yourself.
- **Jobs:** make it production-ready
- **Use when:** I need a login page, I want Sign in with Google, only invited people should see my app
- **Pairs with:** supabase/supabase
- **First try:** Create a free Logto Cloud tenant, pick your app type in the guided setup and try its sample login page. (https://logto.io)

### [louislam/uptime-kuma](https://github.com/louislam/uptime-kuma) · evergreen · needs setup · status: new
- **What:** A friendly dashboard that checks your website every minute and pings you on Telegram, email or Slack when it goes down.
- **Why for you:** One place to watch every live musing (last-bencher, frontrow) and the digest's endpoints, with Slack alerts you already use.
- **Public why:** Find out your app is down before your friends tell you, with alerts to your phone and a public status page.
- **Jobs:** make it production-ready
- **Use when:** my site went down and I didn't notice, I want an alert when my app breaks, I want a status page
- **Pairs with:** healthchecks/healthchecks, upptime/upptime
- **First try:** Open the live demo, add your site's URL as an HTTP monitor, and watch the green heartbeat bars fill in. (https://demo.kuma.pet/start-demo)

### [lovell/sharp](https://github.com/lovell/sharp) · evergreen · install once · status: new
- **What:** A fast image tool that resizes, compresses and converts uploaded photos (for example to small WebP files) inside your app.
- **Why for you:** Shrinks shelf or audit photos before storing them.
- **Public why:** Makes user-uploaded photos load fast by resizing and compressing them automatically, saving storage and bandwidth.
- **Jobs:** make it production-ready
- **Use when:** uploaded photos are huge, pages load slowly because of images, need thumbnails
- **Pairs with:** diegomura/react-pdf, transloadit/uppy
- **First try:** Ask your AI builder to add sharp and resize one test image to an 800px-wide WebP. (https://sharp.pixelplumbing.com)

### [mdn/mdn-http-observatory](https://github.com/mdn/mdn-http-observatory) · evergreen · click and use · status: new
- **What:** Mozilla's free website check that grades your site's security settings from A to F and says what to fix.
- **Why for you:** Paste a musing's Vercel URL and get a grade plus a to-do list in under a minute.
- **Public why:** Get a simple security grade for your site and a short list of settings to turn on.
- **Jobs:** make it production-ready
- **Use when:** quick security check, my hosting asks about security headers, I want an A grade
- **Pairs with:** zaproxy/zaproxy
- **First try:** Open the MDN Observatory page, enter your site URL, and read the failed tests. (https://developer.mozilla.org/en-US/observatory/)

### [mealie-recipes/mealie](https://github.com/mealie-recipes/mealie) · evergreen · needs setup · status: new
- **What:** A self-hosted recipe manager with meal planning and shopping lists, which can import a recipe just from its web link.
- **Why for you:** A full reference for any food or meal-planning musing, and a ready app to run for yourself.
- **Public why:** Run it as your recipe and meal-plan app, or study it for how recipe import, weekly plans and shopping lists should work.
- **Jobs:** build an app faster
- **Use when:** building a recipe or meal-plan app, want a shopping list from recipes
- **Pairs with:** hhursev/recipe-scrapers, openfoodfacts/openfoodfacts-server
- **First try:** Open demo.mealie.io, import a recipe from a URL and add it to a weekly meal plan. (https://demo.mealie.io/)

### [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) · evergreen · needs setup · status: new
- **What:** A fast search engine that gives your app a search box with typo-tolerant, instant results.
- **Why for you:** Good for searching big outlet or product lists by name, even with misspellings.
- **Public why:** Gives your app a proper search bar that forgives typos and shows results as you type, once your data grows large.
- **Jobs:** build an app faster, make it production-ready
- **Use when:** search finds nothing when users misspell, thousands of items to search, want search-as-you-type
- **Pairs with:** oramasearch/orama
- **First try:** Start the free cloud trial (or one Docker command), add a sample JSON file and search it in the built-in preview. (https://www.meilisearch.com)

### [microsoft/accessibility-insights-web](https://github.com/microsoft/accessibility-insights-web) · evergreen · click and use · status: new
- **What:** A free Chrome/Edge extension that highlights accessibility problems on any page, like missing labels or low-contrast text.
- **Why for you:** Quick check that game and quiz screens with playful themes still work for people with poor eyesight or screen readers.
- **Public why:** Make sure people with screen readers or poor eyesight can actually use your app, with one click in your browser.
- **Jobs:** make it production-ready
- **Use when:** is my app accessible, text is hard to read, before a public launch
- **Pairs with:** harlan-zw/unlighthouse
- **First try:** Install it from the Chrome Web Store, open your site, and run FastPass to get a list of issues. (https://accessibilityinsights.io)

### [mikehasa/golive-skill](https://github.com/mikehasa/golive-skill) · new · install once · status: new
- **What:** An add-on for AI builders that takes a finished app live on your own accounts: hosting, database, sign-in, domain, email and test payments, asking before every change.
- **Why for you:** Path from a local musings build to a live Vercel app with a domain.
- **Public why:** Covers the scary part between 'it works on my laptop' and 'real people can use it', step by step, with your approval at each write. Early alpha.
- **Jobs:** make it production-ready, extend Claude
- **Use when:** app works locally, want it online, adding a domain and email, setting up payments in test mode
- **Pairs with:** erkamyaman/safe-anything, supabase/supabase
- **First try:** Install the skill and ask it only to plan (not apply) what your app needs to go live; read the plan. (https://trytofu.ai/)
- **Notes:** Early alpha; it asks before each change to your accounts.

### [nisrulz/app-privacy-policy-generator](https://github.com/nisrulz/app-privacy-policy-generator) · evergreen · click and use · status: new
- **What:** A free web wizard that writes a privacy policy and terms for your app based on the data you tick.
- **Why for you:** Fast privacy and terms pages for any musing that collects emails or logins.
- **Public why:** App stores and sign-in providers ask for a privacy policy; this writes one in minutes.
- **Jobs:** make it production-ready
- **Use when:** the app store wants a privacy policy, Google sign-in asks for a policy URL, I collect emails
- **Pairs with:** orestbida/cookieconsent
- **First try:** Open the site, fill in your app name and tick what data you collect, then download the Markdown. (https://app-privacy-policy-generator.nisrulz.com/)

### [novuhq/novu](https://github.com/novuhq/novu) · evergreen · needs setup · status: new
- **What:** A notification service that sends in-app alerts, emails, SMS and push messages from one place, with a ready bell-icon inbox you drop into your app.
- **Why for you:** One place to send reminders and alerts from any small app by email or in-app.
- **Public why:** Adds a proper notification bell plus email and push reminders to your app without wiring each channel yourself.
- **Jobs:** make it production-ready
- **Use when:** users should get reminders, want a notification bell in my app, send email and in-app alerts together
- **Pairs with:** binwiederhier/ntfy, resend/react-email, triggerdotdev/trigger.dev
- **First try:** Create a free Novu cloud account and send a test in-app notification from the dashboard. (https://novu.co)

### [open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) · evergreen · click and use · status: new
- **What:** A free weather service with forecasts, past weather and air quality for any latitude and longitude, with no API key needed.
- **Why for you:** Weather by lat-long to join with outlet or visit data.
- **Public why:** Adds weather forecasts or history to your app with no sign-up or key. Free for non-commercial use; commercial use needs a paid plan.
- **Jobs:** build an app faster, find data
- **Use when:** my app shows weather, weather for a location, past weather for my data
- **Pairs with:** keplergl/kepler.gl
- **First try:** Open the docs at open-meteo.com, pick your city and copy the sample forecast URL. (https://open-meteo.com)
- **Notes:** The free API is for non-commercial use; data is CC BY 4.0.

### [open-spaced-repetition/ts-fsrs](https://github.com/open-spaced-repetition/ts-fsrs) · evergreen · install once · status: new
- **What:** A small library that schedules flashcard reviews with FSRS, the modern spaced-repetition method used by Anki.
- **Why for you:** Spaced repetition for a learning or quiz musing in one install.
- **Public why:** Gives your learning or quiz app smart review timing, so users see each card right before they would forget it.
- **Jobs:** build an app faster
- **Use when:** building a flashcard app, users should review at the right time, language or exam practice app
- **Pairs with:** ankitects/anki, mawoka-myblock/ClassQuiz
- **First try:** npm install ts-fsrs and schedule a sample card through four ratings.

### [oramasearch/orama](https://github.com/oramasearch/orama) · evergreen · install once · status: new
- **What:** A small search library that runs right inside the web page, so you get full search with no server to run.
- **Why for you:** Quick search over a few thousand rows (products, notes, outlets) inside a static page.
- **Public why:** The easiest way to add good search to a small app or static site: no server, no account, just added to the project.
- **Jobs:** build an app faster
- **Use when:** small app needs a search box, site is static with no backend, want search without paying for a service
- **Pairs with:** meilisearch/meilisearch
- **First try:** Ask your AI builder to add Orama and index the app's existing list of items. (https://orama.com)

### [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) · evergreen · install once · status: new
- **What:** A light, good-looking cookie banner that lets visitors accept or refuse tracking, and actually blocks scripts until they agree.
- **Why for you:** Needed the moment a musing adds analytics and gets visitors from Europe.
- **Public why:** Add a proper cookie consent banner that blocks analytics until visitors say yes.
- **Jobs:** make it production-ready
- **Use when:** I added analytics, visitors from Europe, I need a cookie banner
- **Pairs with:** PostHog/posthog, umami-software/umami
- **First try:** Open the playground, pick a layout and colours, and copy the generated config. (https://playground.cookieconsent.orestbida.com)

### [PaulleDemon/awesome-landing-pages](https://github.com/PaulleDemon/awesome-landing-pages) · evergreen · click and use · status: new
- **What:** A collection of free, responsive landing page templates for apps, portfolios, restaurants and more, as plain web pages.
- **Why for you:** Browse ready layouts to pick a look for a musing's launch page before asking for changes.
- **Public why:** Pick a ready-made landing page that matches your app and just swap in your words and screenshots.
- **Jobs:** make it look good, make it production-ready
- **Use when:** I want a quick one-page site, I don't know what my landing page should look like
- **Pairs with:** arthelokyo/astrowind
- **First try:** Scroll the README previews, pick one template and open its folder to view the live page. (https://github.com/PaulleDemon/awesome-landing-pages)

### [polarsource/polar](https://github.com/polarsource/polar) · evergreen · install once · status: new
- **What:** An open-source checkout and billing service that sells one-off products or subscriptions and handles sales tax for you as the merchant of record.
- **Why for you:** The simplest way to charge for a paid version of a musing or a digital product without setting up tax and invoices.
- **Public why:** Take payments for your app or digital product with a hosted checkout, while Polar handles receipts, tax and VAT.
- **Jobs:** make it production-ready
- **Use when:** I want to charge for my app, I want a paid plan or subscription, I don't want to deal with sales tax
- **Pairs with:** supabase/supabase
- **First try:** Sign up at polar.sh in sandbox mode, create a product with a price and open its shareable checkout link. (https://polar.sh)

### [PostHog/posthog](https://github.com/PostHog/posthog) · evergreen · install once · status: new
- **What:** One free tool for seeing what people do in your app: funnels, session recordings, feature switches, A/B tests and in-app surveys.
- **Why for you:** Same retention and cohort thinking you apply to panels and repeat-purchase data, applied to who comes back to your musings.
- **Public why:** Learn where people drop off, watch recordings of real sessions, and test two versions of a page, all on a generous free tier.
- **Jobs:** make it production-ready, analyse data
- **Use when:** I want to know where users drop off, I want to watch how people use my app, I want to test two versions
- **Pairs with:** getsentry/sentry, umami-software/umami
- **First try:** Create a free PostHog Cloud project, have your AI builder add the snippet, then open your app and watch your own session recording. (https://posthog.com)
- **Notes:** Use the free hosted plan; self-hosting needs a developer.

### [pwa-builder/PWABuilder](https://github.com/pwa-builder/PWABuilder) · evergreen · click and use · status: new
- **What:** A free web tool that checks your website and packages it as an installable app for phones, Windows and app stores.
- **Why for you:** Turns a web musing into an app testers can install on their phones and use offline.
- **Public why:** Let people install your web app on their phone home screen, or put it in app stores, without rebuilding it.
- **Jobs:** make it production-ready
- **Use when:** I want my website to feel like an app, can I put my web app in the Play Store, it should work offline
- **Pairs with:** realfavicongenerator/realfavicongenerator, YUZU-Hub/appscreen
- **First try:** Paste your live app's URL into pwabuilder.com and read the report of what's missing. (https://www.pwabuilder.com)

### [realfavicongenerator/realfavicongenerator](https://github.com/realfavicongenerator/realfavicongenerator) · evergreen · click and use · status: new
- **What:** A free web tool that makes every icon size your site needs (browser tab, iPhone, Android) from one image, and checks them.
- **Why for you:** Fixes the blank-tab-icon look on musings in two minutes.
- **Public why:** Your app shows its own icon in browser tabs, bookmarks and phone home screens, which makes it look finished.
- **Jobs:** make it look good, make it production-ready
- **Use when:** my site has no icon in the tab, the home screen icon looks wrong
- **Pairs with:** pwa-builder/PWABuilder
- **First try:** Upload your logo at realfavicongenerator.net and download the icon pack. (https://realfavicongenerator.net)

### [resend/react-email](https://github.com/resend/react-email) · evergreen · install once · status: new
- **What:** Ready-made, good-looking email templates (welcome, receipt, password reset) that display correctly in Gmail, Outlook and phones.
- **Why for you:** Makes app emails and automated reports look as crafted as your decks instead of plain text.
- **Public why:** Your welcome and reminder emails look professional and don't break in different inboxes.
- **Jobs:** make it production-ready, make it look good
- **Use when:** my app's emails look plain, I need a welcome or reset-password email, emails look broken in Outlook
- **Pairs with:** useplunk/plunk
- **First try:** Browse the free templates at react.email/templates and pick one close to the email your app needs. (https://react.email)

### [satnaing/astro-paper](https://github.com/satnaing/astro-paper) · evergreen · install once · status: new
- **What:** A clean, fast, accessible blog template with search, tags, dark mode and good SEO, free to deploy.
- **Why for you:** A ready home for writing or podcast show notes, deployable in an afternoon.
- **Public why:** Get a fast, professional-looking blog or project site live without designing it from scratch.
- **Jobs:** make it production-ready, make it look good
- **Use when:** I want a blog for my project, I need a simple site for updates, my site loads slowly
- **Pairs with:** decaporg/decap-cms
- **First try:** Open the demo, then use the template button on GitHub to copy it and deploy it free on Vercel or Netlify. (https://astro-paper.pages.dev)

### [seanmorley15/AdventureLog](https://github.com/seanmorley15/AdventureLog) · evergreen · needs setup · status: new
- **What:** A self-hosted travel app for planning trips day by day, logging places visited and seeing them on a world map.
- **Why for you:** A reference for map-plus-itinerary screens in any travel musing.
- **Public why:** Run it for your trips, or study how a good trip planner handles itineraries, flights, lodging, checklists and shared maps.
- **Jobs:** build an app faster, map locations
- **Use when:** building a trip planner, show visited places on a map, plan a multi-day itinerary
- **Pairs with:** umap-project/umap
- **First try:** Open demo.adventurelog.app and build a three-day trip with places on the map. (https://demo.adventurelog.app)

### [sethcottle/littlelink](https://github.com/sethcottle/littlelink) · evergreen · click and use · status: new
- **What:** A free, self-hosted link-in-bio page like Linktree, with 100+ ready brand buttons.
- **Why for you:** One page linking all musings, the blog, Substack and podcasts, hosted free on Vercel.
- **Public why:** One simple page with all your project links for your social bio, with no monthly fee.
- **Jobs:** make it production-ready, make it look good
- **Use when:** I want a link in my bio, one page for all my projects, Linktree without paying
- **Pairs with:** dubinc/dub.link
- **First try:** Fork the repo, edit index.html with your links, and deploy it on Vercel or GitHub Pages. (https://littlelink.io)

### [sherotree/free-backlink-sources](https://github.com/sherotree/free-backlink-sources) · new · click and use · status: new
- **What:** A ranked list of 284 free or freemium places to submit a new product (launch sites, tool directories, communities), with traffic, domain rating and submit links.
- **Why for you:** Launch checklist for a finished musings app.
- **Public why:** Once your app is live, this tells you where to list it so people can find it, starting with the places worth the effort.
- **Jobs:** make it production-ready, build an app faster
- **Use when:** app is live, nobody knows, planning a launch day, want my app found on Google
- **Pairs with:** boringmarketer/boring-marketing-skills
- **First try:** Open the live directory, filter to free, and prepare a tagline, short description, logo and screenshots for the top five. (https://www.uwarp.design/launch)

### [sums001/OpenInbox](https://github.com/sums001/OpenInbox) · new · needs setup · status: new
- **What:** Free business email (you@yourapp.com) with unlimited mailboxes and aliases, deployed with one click into your own free Cloudflare account. Still in beta.
- **Why for you:** A hello@ address for each musings project without paying per inbox.
- **Public why:** Your app gets a professional support or hello address on its own domain for free, which makes it look trustworthy.
- **Jobs:** make it production-ready
- **Use when:** need a support email for my app, have a domain, no email, multiple projects need addresses
- **Pairs with:** marclou/mailcheap
- **First try:** Try the one-click Deploy to Cloudflare on a spare domain and create one hello@ mailbox.
- **Notes:** Beta; try it on a spare domain first.

### [supabase/supabase](https://github.com/supabase/supabase) · evergreen · install once · status: new
- **What:** A ready backend with a database, user sign-in, file storage and an admin dashboard, free to start in the browser.
- **Why for you:** Gives a musing like notice-period or a store-audit app a real database and log-ins instead of browser-only storage.
- **Public why:** Your app's data stops living only on one phone or browser: users get accounts and their data saves properly.
- **Jobs:** make it production-ready, build an app faster
- **Use when:** my app loses data when I refresh, I want friends to have their own accounts, I need somewhere to save user data
- **Pairs with:** coollabsio/coolify, logto-io/logto, transloadit/uppy
- **First try:** Sign up at supabase.com, create a free project and open the Table Editor to make your first table. (https://supabase.com)

### [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) · evergreen · install once · status: new
- **What:** A translation tool for apps: edit text right on the page, auto-translate with machine translation, and manage languages from a dashboard.
- **Why for you:** Adds Hindi, Tamil and other Indian languages to a consumer musing for wider reach.
- **Public why:** Offer your app in more languages, with machine translation as a first draft and easy fixes later.
- **Jobs:** make it production-ready
- **Use when:** I want my app in Hindi or Spanish, users ask for their language
- **First try:** Create a free Tolgee Cloud project, add two languages and auto-translate a few sample phrases. (https://tolgee.io)

### [transloadit/uppy](https://github.com/transloadit/uppy) · evergreen · install once · status: new
- **What:** A drop-in file upload box with drag-and-drop, camera capture, progress bars and resume after a bad connection.
- **Why for you:** Lets field staff upload shelf photos and outlet CSVs from a phone without failed uploads.
- **Public why:** Users can upload photos and files smoothly, even large ones on a weak connection.
- **Jobs:** make it production-ready, run field audits
- **Use when:** users need to upload photos, uploads fail on mobile, I want drag-and-drop file upload
- **Pairs with:** supabase/supabase
- **First try:** Open the live examples on uppy.io and try the Dashboard uploader with a photo from your phone. (https://uppy.io)

### [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) · evergreen · needs setup · status: new
- **What:** A service for running tasks in the background or on a schedule, like morning emails or slow AI jobs, with retries and a dashboard.
- **Why for you:** Runs a daily digest or scheduled data pull without keeping a computer on.
- **Public why:** Lets your app do things on a timer or in the background (daily reminders, weekly summaries, slow AI jobs) without timing out.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** send a reminder every morning, a slow task keeps timing out, run something every week
- **Pairs with:** binwiederhier/ntfy, novuhq/novu
- **First try:** Sign up for Trigger.dev cloud and run the hello-world task from its quick start. (https://trigger.dev)

### [tw93/Pake](https://github.com/tw93/Pake) · evergreen · install once · status: new
- **What:** Turns any website into a small desktop app for Mac, Windows or Linux with one command.
- **Why for you:** Packages a dashboard or internal tool as a desktop app for colleagues who prefer an icon.
- **Public why:** Give people a real desktop app for your web project, small and light, without learning app development.
- **Jobs:** make it production-ready
- **Use when:** I want a desktop version of my app, users want an icon, not a browser tab
- **Pairs with:** pwa-builder/PWABuilder
- **First try:** Download one of the ready-made apps from the Releases page to see the result, then package your own URL. (https://github.com/tw93/Pake/releases)

### [ueberdosis/tiptap](https://github.com/ueberdosis/tiptap) · evergreen · install once · status: new
- **What:** A rich-text editor you add to your app so users can write with bold, lists, headings, links and images, like a mini Notion.
- **Why for you:** A proper writing box for a notes, journal or script-drafting app.
- **Public why:** Replaces a plain text box with a proper writing editor (formatting, lists, images) that feels professional.
- **Jobs:** build an app faster, make it look good
- **Use when:** users write notes or posts, plain text box feels basic, want Notion-like editing
- **Pairs with:** instantdb/instant, yjs/yjs
- **First try:** Try the editor on tiptap.dev, then ask your AI builder to swap one text box for it. (https://tiptap.dev)

### [upptime/upptime](https://github.com/upptime/upptime) · evergreen · install once · status: new
- **What:** A free uptime checker and public status page that runs entirely on GitHub, with no server to rent.
- **Why for you:** Your musings already live on GitHub and Vercel, so this adds a status page for them at zero cost and no box to maintain.
- **Public why:** If your project is on GitHub, you get uptime checks and a nice status page for free without running any server.
- **Jobs:** make it production-ready
- **Use when:** I want a free status page, I don't want to run a server, people ask if my app is down
- **Pairs with:** louislam/uptime-kuma
- **First try:** Click 'Use this template' on the repo, put your site URL in .upptimerc.yml, and let the first check run. (https://upptime.js.org)

### [usememos/memos](https://github.com/usememos/memos) · evergreen · install once · status: new
- **What:** A lightweight self-hosted notes and journal app that keeps short entries on a personal timeline, private or shared.
- **Why for you:** A quick self-hosted journal, and a reference for timeline-style entry apps.
- **Public why:** A ready journal or quick-notes app you can run, or a reference for timeline entries, tags and sharing in your own journal app.
- **Jobs:** build an app faster
- **Use when:** building a journal app, quick daily notes, private timeline of thoughts
- **Pairs with:** iSoron/uhabits
- **First try:** Open demo.usememos.com and write three tagged entries. (https://demo.usememos.com)

### [useplunk/plunk](https://github.com/useplunk/plunk) · evergreen · install once · status: new
- **What:** An open-source email service that sends app emails (sign-up, receipts) plus newsletters and simple email automations, hosted cheaply or self-hosted.
- **Why for you:** One place to send app emails and follow-up sequences for a sampling or panel programme.
- **Public why:** Your app can send real emails (welcome, reminders, updates) from your own domain without landing in spam.
- **Jobs:** make it production-ready, automate routine work
- **Use when:** my app needs to send emails, I want a welcome email when someone signs up, I want reminder emails
- **Pairs with:** knadh/listmonk, resend/react-email
- **First try:** Create a free account at useplunk.com, verify your domain and send yourself a test email from the dashboard. (https://www.useplunk.com)

### [vercel/satori](https://github.com/vercel/satori) · evergreen · install once · status: new
- **What:** The engine behind automatic social preview images: makes a neat card image for each page when your link is shared.
- **Why for you:** Each frontrow set or quiz result can share with its own preview card on WhatsApp and LinkedIn.
- **Public why:** Make your links look professional when shared, with an auto-made preview card for every page.
- **Jobs:** make it production-ready, make it look good
- **Use when:** my link looks blank when shared, I want share cards, results people can share
- **First try:** Open the OG playground, edit the sample card with your app name and colours, and see the image update live. (https://og-playground.vercel.app)
- **Notes:** A code library, not an app; an AI builder adds it in one step. The browser playground shows what it does.

### [withastro/starlight](https://github.com/withastro/starlight) · evergreen · install once · status: new
- **What:** Makes a clean help-center or docs site with search, dark mode and mobile layout from simple Markdown pages.
- **Why for you:** A help page or 'how to play' guide for games like last-bencher, written in plain Markdown.
- **Public why:** Give your users a proper help center or guide with search, without designing anything.
- **Jobs:** make it production-ready, build an app faster
- **Use when:** users keep asking the same questions, I need a help page, I want docs for my tool
- **First try:** Have your AI builder create a Starlight site, write a 'Getting started' page in Markdown, and deploy it to Vercel. (https://starlight.astro.build)

### [yjs/yjs](https://github.com/yjs/yjs) · evergreen · install once · status: new
- **What:** A library that lets several people edit the same text, board or list at the same time without overwriting each other.
- **Why for you:** Useful if a shared notes or planning tool ever needs Google-Docs-style co-editing.
- **Public why:** Adds real-time co-editing, like Google Docs, to a notes, whiteboard or planner app.
- **Jobs:** build an app faster
- **Use when:** two people edit the same document, want live cursors and co-editing, changes keep overwriting each other
- **Pairs with:** instantdb/instant, ueberdosis/tiptap
- **First try:** Open the demos on yjs.dev and try the shared text editor in two browser tabs. (https://yjs.dev)

### [YUZU-Hub/appscreen](https://github.com/YUZU-Hub/appscreen) · evergreen · click and use · status: new
- **What:** A free browser tool to make App Store and Play Store screenshots with backgrounds, captions and 3D phone frames.
- **Why for you:** Quick store-ready visuals for a musing game like last-bencher, in the same craft as your decks.
- **Public why:** Make your app look professional in store listings and launch posts without design software.
- **Jobs:** make it look good, make it production-ready
- **Use when:** I'm putting my app in a store, I need nice screenshots for a launch post
- **Pairs with:** pwa-builder/PWABuilder
- **First try:** Open the hosted tool, drop in one app screenshot, add a caption and export. (https://yuzu-hub.github.io/appscreen/)

### [zaproxy/zaproxy](https://github.com/zaproxy/zaproxy) · evergreen · install once · status: new
- **What:** A free desktop app that pokes at your website the way an attacker would and lists security holes.
- **Why for you:** A one-time health check on any musing that takes sign-ups or user input before you share it widely.
- **Public why:** Run a basic security check on your own site from a desktop app, no security background needed for the quick scan.
- **Jobs:** make it production-ready
- **Use when:** is my site secure, my app has a login or form, before inviting real users
- **Pairs with:** gitleaks/gitleaks, mdn/mdn-http-observatory
- **First try:** Install ZAP from zaproxy.org, choose Automated Scan, paste your site URL, and look at the red and orange alerts. (https://www.zaproxy.org)

## n. Open models and AI parts

### [chroma-core/chroma](https://github.com/chroma-core/chroma) · evergreen · install once · status: new
- **What:** An easy database for AI search: store text as meaning-vectors and find the closest matches.
- **Why for you:** Search across notes or survey verbatims by meaning, not exact words.
- **Public why:** The simplest way to add 'search by meaning' or 'find similar items' to an app; runs locally or on a hosted free credit.
- **Jobs:** build an app faster, use open AI models
- **Use when:** I want search that understands what people mean, my chatbot should answer from my own documents, show similar items
- **Pairs with:** hf:sentence-transformers/all-MiniLM-L6-v2, vercel/ai
- **First try:** Have your AI builder load 50 of your notes into a local Chroma collection and run one search. (https://www.trychroma.com)

### [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) · evergreen · install once · status: new
- **What:** Google's ready AI parts that detect faces, hands, body pose and objects live from a camera, in the browser or on a phone.
- **Why for you:** Hand or face gestures as game controls.
- **Public why:** Adds camera tricks to an app (hand gestures, face filters, pose for fitness counts) that run on the user's device for free.
- **Jobs:** make games, use open AI models
- **Use when:** control my game with hand gestures, count exercise reps from the camera, add face filters
- **Pairs with:** huggingface/transformers.js
- **First try:** Open the web demos, try hand tracking, then ask your AI builder to add it to one page. (https://google-ai-edge.github.io/mediapipe-samples-web/#/home)

### [gradio-app/gradio](https://github.com/gradio-app/gradio) · evergreen · install once · status: new
- **What:** Builds a simple web page for any AI model or script in a few lines, and can share it with a public link.
- **Why for you:** Fast way to give colleagues a click-to-try page for a model or analysis without building a full app.
- **Public why:** Turns an AI feature into a shareable web demo, which is also how you host one free on Hugging Face Spaces.
- **Jobs:** use open AI models, build an app faster
- **Use when:** show my AI idea to friends, quick demo page for a model, put my tool on a free Space
- **Pairs with:** hf:openai/whisper-large-v3-turbo, hf:ZhengPeng7/BiRefNet
- **First try:** Ask your AI builder for a Gradio page that wraps one model, run it, and open the share link. (https://www.gradio.app)

### [hf:ACE-Music/Ace-Step-v1.5](https://huggingface.co/spaces/ACE-Music/Ace-Step-v1.5) · evergreen · click and use · status: new
- **What:** A free online demo of an open music generator that makes full songs or instrumentals from a text description.
- **Why for you:** Background music for a game or a podcast intro.
- **Public why:** Make background music, jingles or game soundtracks for your project from a description, with an MIT-licensed model.
- **Jobs:** make games, make podcasts and content
- **Use when:** my game needs background music, a jingle for my app or podcast, sound loops for a video
- **Pairs with:** audacity/audacity
- **First try:** Open the Space, describe a 30-second calm instrumental, and download it.

### [hf:ai4bharat/indic-conformer-600m-multilingual](https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual) · evergreen · needs setup · status: new
- **What:** A speech-to-text model built for 22 Indian languages, from the AI4Bharat lab at IIT Madras.
- **Why for you:** Handles Hindi, Tamil or Telugu shopper interviews and field-team voice notes better than English-first models.
- **Public why:** If your users speak Indian languages, this transcribes them far better than English-first models.
- **Jobs:** use open AI models, collect consumer voice
- **Use when:** users speak Hindi, Tamil or other Indian languages, transcribe regional voice notes
- **Pairs with:** hf:ai4bharat/indictrans2-en-indic-1B, hf:openai/whisper-large-v3-turbo
- **First try:** Read the model card's usage example, then ask your AI builder to run it on one short Hindi or Tamil clip.
- **Notes:** No running demo Space; needs setup through an AI builder.

### [hf:ai4bharat/indic-parler-tts](https://huggingface.co/ai4bharat/indic-parler-tts) · evergreen · needs setup · status: new
- **What:** A text-to-speech model that speaks 20+ Indian languages and English, where you describe the voice you want in words.
- **Why for you:** Regional-language voiceovers for Indian consumer content and podcasts without hiring voice artists.
- **Public why:** Adds spoken Hindi, Tamil, Bengali and other Indian languages to your app, which most voice models do poorly.
- **Jobs:** use open AI models, make podcasts and content
- **Use when:** my app needs Indian-language voice, make regional audio content
- **Pairs with:** hf:ai4bharat/indictrans2-en-indic-1B, hf:hexgrad/Kokoro-82M
- **First try:** Read the model card example and ask your AI builder to generate one Hindi sentence with a described voice.
- **Notes:** Demo Space is paused; needs setup through an AI builder.

### [hf:ai4bharat/indictrans2-en-indic-1B](https://huggingface.co/ai4bharat/indictrans2-en-indic-1B) · evergreen · needs setup · status: new
- **What:** A translation model from AI4Bharat that translates English into all 22 scheduled Indian languages.
- **Why for you:** Translates survey questions, app text and consumer messaging into regional languages accurately.
- **Public why:** Makes your app available in Hindi, Tamil, Bengali and other Indian languages with good translation quality.
- **Jobs:** use open AI models, build an app faster
- **Use when:** translate my app into Indian languages, translate survey questions, reach non-English users
- **Pairs with:** hf:ai4bharat/indic-conformer-600m-multilingual, hf:ai4bharat/indic-parler-tts
- **First try:** Read the model card's example and ask your AI builder to translate five app strings into Hindi and Tamil.

### [hf:BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) · evergreen · needs setup · status: new
- **What:** A model that turns text into number fingerprints so your app can find passages by meaning, in 100+ languages.
- **Why for you:** Powers search over your own readings or past reports by meaning, not just matching words.
- **Public why:** Adds search by meaning to your app: users find the right note or document even when they use different words.
- **Jobs:** use open AI models, build an app faster
- **Use when:** search my own documents, find similar notes or products, chat with my files
- **Pairs with:** huggingface/transformers.js, Mintplex-Labs/anything-llm
- **First try:** Ask your AI builder to embed 20 of your notes with bge-m3 and run one search question against them.

### [hf:black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) · evergreen · click and use · status: new
- **What:** A fast open image generator that makes good pictures from a text prompt in a few steps.
- **Why for you:** Quick concept art and mood images for game screens and deck visuals, free to use commercially.
- **Public why:** Lets your app or game make images from text, with a licence that allows commercial use.
- **Jobs:** use open AI models, make slides and visuals, make games
- **Use when:** need illustrations for my app, generate images from text, placeholder art for a game
- **Pairs with:** invoke-ai/InvokeAI
- **First try:** Open the FLUX.1-schnell Space, type a prompt for one game screen, and save the best image. (https://huggingface.co/spaces/black-forest-labs/FLUX.1-schnell)

### [hf:cardiffnlp/twitter-roberta-base-sentiment-latest](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest) · evergreen · install once · status: new
- **What:** A popular model that labels short text like reviews or posts as positive, neutral or negative.
- **Why for you:** Fast first pass of sentiment over scraped reviews, YouTube comments or open-ended survey answers.
- **Public why:** Lets your app tell whether user feedback or reviews are happy, neutral or unhappy, automatically.
- **Jobs:** use open AI models, collect consumer voice, analyse data
- **Use when:** sort feedback into happy and unhappy, score reviews or comments, see the mood of user messages
- **Pairs with:** egbertbouman/youtube-comment-downloader, hyp1231/AmazonReviews2023
- **First try:** Paste three reviews into the model page's test box and check the labels it gives.

### [hf:facebook/bart-large-cnn](https://huggingface.co/facebook/bart-large-cnn) · evergreen · install once · status: new
- **What:** A well-known model that shortens long articles or notes into a short summary.
- **Why for you:** Shorten long notes or articles into digest-sized blurbs.
- **Public why:** A free, offline way to give an app 'summarise this' for articles, reviews or notes without paying for an AI service.
- **Jobs:** use open AI models, make podcasts and content
- **Use when:** summarise long articles in my app, short previews for saved links, TL;DR for user notes
- **Pairs with:** hf:sentence-transformers/all-MiniLM-L6-v2
- **First try:** Ask your AI builder to summarise one long article with it and compare to the original.

### [hf:facebook/bart-large-mnli](https://huggingface.co/facebook/bart-large-mnli) · evergreen · install once · status: new
- **What:** A model that sorts text into any categories you name, with no training needed.
- **Why for you:** Tags open-ended survey answers or reviews into your own themes like price, smell or packaging.
- **Public why:** Lets your app sort messages, tickets or notes into categories you choose, without training a model.
- **Jobs:** use open AI models, analyse data, collect consumer voice
- **Use when:** sort feedback into my own categories, auto-tag notes or tickets
- **Pairs with:** hf:cardiffnlp/twitter-roberta-base-sentiment-latest
- **First try:** In the model page's test box, paste one review with the labels price, quality, delivery and see the scores.

### [hf:Falconsai/nsfw_image_detection](https://huggingface.co/Falconsai/nsfw_image_detection) · evergreen · install once · status: new
- **What:** A small model that flags adult images so they can be blocked before showing in an app.
- **Why for you:** Safety check for any app where people upload photos.
- **Public why:** A simple safety filter for apps where users upload pictures, such as profiles, galleries or photo contests.
- **Jobs:** use open AI models, make it production-ready
- **Use when:** users can upload photos, I need to keep my app family-friendly, moderate profile pictures
- **Pairs with:** hf:Qwen/Qwen3Guard-Gen-0.6B, transloadit/uppy
- **First try:** Ask your AI builder to check five test images and print safe or unsafe for each.

### [hf:finegrain/finegrain-image-enhancer](https://huggingface.co/spaces/finegrain/finegrain-image-enhancer) · evergreen · click and use · status: new
- **What:** A free web page that upscales and sharpens small or blurry images.
- **Why for you:** Rescues low-resolution pack shots and logos before they go into a deck.
- **Public why:** Makes small or blurry pictures sharp enough for your app, site or slides, with no install.
- **Jobs:** try AI apps, make slides and visuals, make it look good
- **Use when:** my images look blurry, need a bigger version of a picture
- **Pairs with:** hf:ZhengPeng7/BiRefNet, upscayl/upscayl
- **First try:** Open the Space, upload a small logo or product shot, and compare the before and after.

### [hf:google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it) · evergreen · install once · status: new
- **What:** Google's small open model that understands text, images and audio, built to run on phones and laptops.
- **Why for you:** One local model that can read a shelf photo and a voice note as well as text, useful for audit prototypes.
- **Public why:** A free AI model that can look at photos and listen to audio as well as chat, for apps that run on the device.
- **Jobs:** use open AI models, build an app faster
- **Use when:** my app needs to understand photos, run AI on a phone or laptop, free alternative to paid AI APIs
- **Pairs with:** hf:Qwen/Qwen3.5-4B, ollama/ollama
- **First try:** Download Gemma 4 E4B in a local model app and ask it to describe a photo from your phone.

### [hf:google/siglip2-base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224) · evergreen · install once · status: new
- **What:** Sorts images into any labels you type (like 'shoe', 'bottle', 'receipt') without training a model.
- **Why for you:** Auto-tag product or shelf photos by category.
- **Public why:** Lets an app auto-tag or sort photos into your own categories right away, and search photos with words.
- **Jobs:** use open AI models, run field audits
- **Use when:** auto-tag uploaded photos, sort pictures into my own categories, search images by typing words
- **Pairs with:** hf:vikhyatk/moondream2, qdrant/qdrant
- **First try:** Ask your AI builder to score three photos against five labels you write.

### [hf:hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) · evergreen · click and use · status: new
- **What:** A tiny text-to-speech model with natural voices that runs even on a laptop without a graphics card.
- **Why for you:** Free narration for NotebookLM-style podcast scripts and voiceovers for game characters in last-bencher.
- **Public why:** Gives your app or game natural-sounding spoken audio for free, running on ordinary computers.
- **Jobs:** use open AI models, make podcasts and content, make games
- **Use when:** my app should read text aloud, add voiceover to a game or video, make a podcast from a script
- **Pairs with:** remsky/Kokoro-FastAPI, souzatharsis/podcastfy
- **First try:** Open the Kokoro-TTS Space, paste a paragraph, try three voices and download the audio. (https://huggingface.co/spaces/hexgrad/Kokoro-TTS)

### [hf:HuggingFaceTB/SmolVLM-256M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct) · evergreen · install once · status: new
- **What:** A tiny image-and-text model that can describe pictures and read simple documents, small enough for a browser or phone.
- **Why for you:** Image descriptions on weak hardware or offline.
- **Public why:** The smallest useful model for describing images or reading simple pages, so photo features work offline or in the browser.
- **Jobs:** use open AI models
- **Use when:** image captions that work offline, describe photos on a phone or cheap laptop, read a simple document photo
- **Pairs with:** hf:vikhyatk/moondream2, huggingface/transformers.js
- **First try:** Ask your AI builder to caption one image with it and time how long it takes.

### [hf:microsoft/Florence-2-large](https://huggingface.co/microsoft/Florence-2-large) · evergreen · needs setup · status: new
- **What:** A small Microsoft vision model that captions photos, finds and boxes objects, and reads text in images.
- **Why for you:** One model to caption and box items in shelf or outlet photos when prototyping a store-audit tool.
- **Public why:** Lets your app describe photos, spot objects and read text in them using one free model.
- **Jobs:** use open AI models, run field audits
- **Use when:** describe uploaded photos, find objects in a picture, auto-tag images
- **Pairs with:** hf:ZhengPeng7/BiRefNet, HumanSignal/label-studio
- **First try:** Ask your AI builder to run Florence-2 on one photo with the caption and object-detection tasks.

### [hf:microsoft/Phi-4-mini-instruct](https://huggingface.co/microsoft/Phi-4-mini-instruct) · evergreen · install once · status: new
- **What:** A small open language model that runs on a laptop and is good at following instructions and giving neat JSON answers.
- **Why for you:** Turn messy text into clean structured fields offline.
- **Public why:** A free local model for turning messy text into tidy fields (names, dates, amounts) your app can save, with no API bill.
- **Jobs:** use open AI models, analyse data
- **Use when:** pull fields out of messy text, my app needs AI but no paid API, fill a form from a pasted message
- **Pairs with:** ollama/ollama, vercel/ai
- **First try:** Run it through a local model app and ask for JSON from one messy paragraph.

### [hf:openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) · evergreen · install once · status: new
- **What:** A fast, accurate speech-to-text model that turns recordings in about 100 languages into text.
- **Why for you:** Transcribes consumer interviews, store-visit voice notes and podcast drafts before you code or summarise them.
- **Public why:** Lets your app turn voice notes, meetings or uploaded audio into text without paying per minute.
- **Jobs:** use open AI models, collect consumer voice, make podcasts and content
- **Use when:** add voice notes to my app, transcribe interviews or calls, make captions from audio
- **Pairs with:** chidiwilliams/buzz, Zackriya-Solutions/meetily
- **First try:** Open the openai/whisper Space, upload a 1-minute voice note and check the transcript quality. (https://huggingface.co/spaces/openai/whisper)

### [hf:papluca/xlm-roberta-base-language-detection](https://huggingface.co/papluca/xlm-roberta-base-language-detection) · evergreen · install once · status: new
- **What:** A model that tells which of 20 languages a piece of text is written in.
- **Why for you:** Sort mixed-language comments before analysis.
- **Public why:** Lets an app spot the language of a message so it can route, translate or filter it, useful for multilingual users.
- **Jobs:** use open AI models, collect consumer voice
- **Use when:** users write in different languages, sort feedback by language, send text to the right translator
- **Pairs with:** hf:ai4bharat/indictrans2-en-indic-1B
- **First try:** Ask your AI builder to label ten sample sentences in different languages.

### [hf:Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) · evergreen · install once · status: new
- **What:** A small open AI model from Alibaba that chats, writes and reads images, small enough to run on a good laptop.
- **Why for you:** Private, free drafting and tagging of survey or review text on your own machine, with nothing sent out.
- **Public why:** Lets your app use a capable AI model without paying per message or sending users' data to a big provider.
- **Jobs:** use open AI models, build an app faster
- **Use when:** I don't want to pay per AI message, keep users' data private, app should work offline
- **Pairs with:** janhq/jan, ollama/ollama
- **First try:** Install a local model app, download Qwen3.5 4B, and ask it to summarise one page of your notes.

### [hf:Qwen/Qwen3Guard-Gen-0.6B](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B) · evergreen · install once · status: new
- **What:** A small safety model that checks text, from users or from an AI, and labels it safe, unsafe or borderline.
- **Why for you:** Keep a public persona chat or comment box clean.
- **Public why:** Lets an app with user posts or an AI chat block harmful or abusive text, in many languages, with a model small enough for a laptop.
- **Jobs:** use open AI models, make it production-ready
- **Use when:** people can post comments in my app, my AI chat must not say harmful things, I need basic content moderation
- **Pairs with:** hf:Falconsai/nsfw_image_detection, vercel/ai
- **First try:** Ask your AI builder to run 10 sample messages through it and show the safety label for each.

### [hf:ResembleAI/chatterbox](https://huggingface.co/ResembleAI/chatterbox) · evergreen · click and use · status: new
- **What:** An open text-to-speech model that can copy a voice from a short sample and lets you dial emotion up or down.
- **Why for you:** Gives frontrow comedy personas distinct, expressive voices instead of one flat narrator.
- **Public why:** Makes characters or narrators sound expressive and different from each other, in your own voice if you want.
- **Jobs:** use open AI models, make podcasts and content, make games
- **Use when:** characters need different voices, clone my own voice for narration, speech should sound emotional
- **Pairs with:** hf:hexgrad/Kokoro-82M
- **First try:** Open the Chatterbox Space, record 10 seconds of your voice, and have it read a line in that voice. (https://huggingface.co/spaces/ResembleAI/Chatterbox)

### [hf:sentence-transformers/all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) · evergreen · install once · status: new
- **What:** A small, fast model that turns sentences into numbers so you can find texts that mean the same thing.
- **Why for you:** Group similar consumer comments or match product names across lists.
- **Public why:** The most-used small model for 'find similar', duplicate spotting and matching; runs on a laptop or even in the browser.
- **Jobs:** use open AI models, analyse data
- **Use when:** find duplicate or similar entries, match items between two lists, power search by meaning
- **Pairs with:** chroma-core/chroma, huggingface/transformers.js, qdrant/qdrant
- **First try:** Ask your AI builder to embed 20 sample sentences and print the 3 closest matches for one of them.

### [hf:Tongyi-MAI/Z-Image-Turbo](https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo) · evergreen · click and use · status: new
- **What:** A free online demo of a fast, open image generator that makes realistic pictures and handles text in images well.
- **Why for you:** Quick art and icons for games and decks.
- **Public why:** Make images for your app (backgrounds, illustrations, placeholder product shots) for free, with a licence that allows commercial use.
- **Jobs:** make it look good, make games, make slides and visuals
- **Use when:** I need images for my app, make a hero picture for my landing page, game art placeholders
- **Pairs with:** hf:ZhengPeng7/BiRefNet, upscayl/upscayl
- **First try:** Open the Space, type a description of one app image, and download the best result.

### [hf:TTS-AGI/TTS-Arena-V2](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2) · evergreen · click and use · status: new
- **What:** A free web page where you hear two voice models read the same text, vote for the better one, and see a ranking.
- **Why for you:** Quick way to pick the right voice model for podcast scripts before wiring one in.
- **Public why:** Lets you compare text-to-speech models by ear before deciding which one to add to your project.
- **Jobs:** try AI apps, use open AI models, make podcasts and content
- **Use when:** choosing a voice for my app, which text-to-speech sounds best
- **Pairs with:** hf:hexgrad/Kokoro-82M, hf:ResembleAI/chatterbox
- **First try:** Open the Space, do five blind votes, then check the leaderboard tab for open models near the top.

### [hf:vikhyatk/moondream2](https://huggingface.co/vikhyatk/moondream2) · evergreen · install once · status: new
- **What:** A small vision model that describes images, answers questions about them and finds objects, and runs on a laptop.
- **Why for you:** Describe shelf or store photos, or caption game art.
- **Public why:** Adds 'what's in this photo?' to an app (captions, questions, counting things) with a model small enough for an ordinary laptop.
- **Jobs:** use open AI models, run field audits
- **Use when:** auto-caption uploaded images, ask questions about a photo, count items in a picture
- **Pairs with:** hf:microsoft/Florence-2-large, ollama/ollama
- **First try:** Ask your AI builder to run it on one photo and ask 'what is in this image?'.

### [hf:ZhengPeng7/BiRefNet](https://huggingface.co/ZhengPeng7/BiRefNet) · evergreen · click and use · status: new
- **What:** A high-quality background-removal model that cuts people or products cleanly out of photos.
- **Why for you:** Clean product cut-outs for decks and mock packs without a designer (RMBG-2.0 is similar but non-commercial).
- **Public why:** Adds a remove-background button to your app with results close to paid tools, free for commercial use.
- **Jobs:** use open AI models, make slides and visuals, make it look good
- **Use when:** remove background from photos, make product cut-outs, make profile pictures cleaner
- **Pairs with:** upscayl/upscayl
- **First try:** Open the BiRefNet demo Space, upload a product photo and download the transparent cut-out. (https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo)

### [huggingface/transformers.js](https://github.com/huggingface/transformers.js) · evergreen · needs setup · status: new
- **What:** Runs open AI models straight in the web browser, so a web app can do speech, search or image tasks with no server.
- **Why for you:** Lets small web apps like the musings run AI features on the visitor's device while staying free to host on Vercel.
- **Public why:** Your web app gets AI features that run on the user's own device: no server, no API key, nothing to pay.
- **Jobs:** use open AI models, build an app faster
- **Use when:** add AI to a static website, no budget for a server or API, keep user data on their device
- **Pairs with:** hf:BAAI/bge-m3, hf:openai/whisper-large-v3-turbo
- **First try:** Open one of the online demos linked in the README to see a model running in your browser. (https://huggingface.co/docs/transformers.js)

### [imgly/background-removal-js](https://github.com/imgly/background-removal-js) · evergreen · install once · status: new
- **What:** Removes the background from photos right in the browser, no server needed.
- **Why for you:** Clean product shots or avatars for a game or deck.
- **Public why:** Gives an app one-click cut-out photos (product shots, avatars, stickers) on the user's device. Note: AGPL licence, so free for open-source apps; closed apps need a paid licence.
- **Jobs:** make it look good, build an app faster
- **Use when:** users upload product or profile photos, make stickers or cut-outs, I want backgrounds removed for free
- **Pairs with:** hf:ZhengPeng7/BiRefNet
- **First try:** Try the interactive demo with one photo, then check whether the AGPL licence suits your app. (https://img.ly/showcases/cesdk/web/background-removal/web)
- **Notes:** AGPL-3.0: a public app using it may need to share its code.

### [moonshine-ai/moonshine](https://github.com/moonshine-ai/moonshine) · evergreen · install once · status: new
- **What:** Fast speech-to-text and text-to-speech models that run on the device, including in the browser, with no account or keys.
- **Why for you:** Live voice input for an app, private and free.
- **Public why:** Lets an app take live voice input or read text aloud on the user's device, quickly and privately, without paid APIs.
- **Jobs:** use open AI models, make podcasts and content
- **Use when:** users should talk instead of type, live captions in my app, I want voice features with no API bill
- **Pairs with:** hf:hexgrad/Kokoro-82M, hf:openai/whisper-large-v3-turbo
- **First try:** Ask your AI builder to install it and transcribe 30 seconds from your microphone. (https://moonshine.ai)

### [naptha/tesseract.js](https://github.com/naptha/tesseract.js) · evergreen · install once · status: new
- **What:** Reads text from photos and scans right inside the web browser, in over 100 languages.
- **Why for you:** Read printed text off receipts, bills or shelf photos without a server.
- **Public why:** Lets an app read text from a receipt, label or scanned page on the user's device, with no server or paid API.
- **Jobs:** build an app faster, use open AI models
- **Use when:** scan receipts in my expense app, pull text out of a photo, read labels without sending images anywhere
- **Pairs with:** transloadit/uppy
- **First try:** Try the demo site with a receipt photo, then ask your AI builder to add the same to your app. (https://tesseract.projectnaptha.com)

### [ollama/ollama](https://github.com/ollama/ollama) · evergreen · install once · status: new
- **What:** A simple app that downloads and runs open AI models on your own computer, one command per model.
- **Why for you:** Run Qwen or Gemma locally to tag private consumer data and test prompts without API bills.
- **Public why:** The easiest way to run free AI models on your computer and plug them into your app instead of a paid API.
- **Jobs:** use open AI models, build an app faster
- **Use when:** run AI on my own computer, stop paying for AI API calls, test my app's AI offline
- **Pairs with:** hf:Qwen/Qwen3.5-4B, janhq/jan, open-webui/open-webui
- **First try:** Install Ollama, run one small model, and ask it a question in the terminal. (https://ollama.com)

### [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) · evergreen · install once · status: new
- **What:** A widely used open toolkit that reads text from photos, scans and PDFs, including tables, in 100+ languages.
- **Why for you:** Reads printed bills, price tags and shelf labels from field-audit photos into text you can analyse.
- **Public why:** Lets your app pull text out of photos and scanned documents, like receipts or forms, for free.
- **Jobs:** use open AI models, run field audits, find data
- **Use when:** read text from photos, scan receipts or bills, turn scanned PDFs into text
- **Pairs with:** hiroi-sora/Umi-OCR, opendatalab/MinerU
- **First try:** Install it with one pip command and run it on a photo of a receipt; check the text it returns. (https://aistudio.baidu.com/paddleocr)

### [qdrant/qdrant](https://github.com/qdrant/qdrant) · evergreen · needs setup · status: new
- **What:** A fast vector database with a free cloud tier, built for search by meaning and 'recommend items like this'.
- **Why for you:** Recommend similar products or outlets from liked and disliked examples.
- **Public why:** Good when your app needs recommendations ('more like this, less like that') or search by meaning that keeps working as data grows.
- **Jobs:** build an app faster, use open AI models
- **Use when:** I want 'you may also like' suggestions, search by meaning over thousands of items, I need a hosted free tier
- **Pairs with:** chroma-core/chroma, hf:sentence-transformers/all-MiniLM-L6-v2
- **First try:** Create a free Qdrant Cloud cluster and ask your AI builder to load 100 items and try its recommend feature. (https://cloud.qdrant.io)

### [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) · evergreen · install once · status: new
- **What:** The best-known YOLO toolkit for spotting and counting objects in photos and video, with ready-made models.
- **Why for you:** Counting facings or products on shelf photos in an audit prototype; AGPL licence, so commercial use needs care.
- **Public why:** Lets your app find and count things in photos or camera feeds. AGPL licence: fine for hobby use, check before selling.
- **Jobs:** use open AI models, run field audits
- **Use when:** count items in a photo, detect objects in camera video
- **Pairs with:** cvat-ai/cvat, HumanSignal/label-studio
- **First try:** Install with pip and run the ready model on one photo; look at the boxed result image. (https://docs.ultralytics.com)
- **Notes:** AGPL-3.0: if your app uses it and is shared publicly, your code may need to be open too.

### [vercel/ai](https://github.com/vercel/ai) · evergreen · install once · status: new
- **What:** A free library that adds a chat box or AI replies to a web app, working with most AI model providers.
- **Why for you:** Quick way to put a persona chat into a game or tool, e.g. a comedy-persona bot.
- **Public why:** The standard way to add a streaming AI chat or AI feature to a web app without locking into one provider.
- **Jobs:** build an app faster, use open AI models
- **Use when:** I want a chat assistant inside my app, my app should write or answer things with AI, I want to switch AI providers later
- **Pairs with:** chroma-core/chroma, ollama/ollama
- **First try:** Ask your AI builder to add a one-page chat to your app with the AI SDK and test one message. (https://ai-sdk.dev)
