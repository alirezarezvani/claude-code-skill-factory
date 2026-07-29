---
name: social-media-analyzer
description: Calculates social media engagement metrics and ROI across platforms. Use when asked to "analyze campaign," "calculate engagement rate," "measure ROI," or "compare platform performance."
---

# Social Media Campaign Analyzer

This skill calculates social media campaign metrics, compares platform benchmarks, and identifies performance changes.

## Capabilities

- **Multi-Platform Analysis**: Track performance across Facebook, Instagram, X/Twitter, LinkedIn, TikTok
- **Engagement Metrics**: Calculate engagement rate, reach, impressions, click-through rate
- **ROI Analysis**: Measure cost per engagement, cost per click, return on ad spend
- **Audience Insights**: Analyze demographics, peak engagement times, content performance
- **Trend Detection**: Identify high-performing content types and posting patterns
- **Competitive Benchmarking**: Compare performance against industry standards

## Input Requirements

Campaign data including:
- **Platform metrics**: Likes, comments, shares, saves, clicks
- **Reach data**: Impressions, unique reach, follower growth
- **Cost data**: Ad spend, campaign budget (for ROI calculations)
- **Content details**: Post type (image, video, carousel), posting time, hashtags
- **Time period**: Date range for analysis
- **Source evidence**: Exporter/API source, collection timestamp, post URL or ID

Formats accepted:
- JSON with structured campaign data
- CSV exports from social media platforms
- Xquik exports or other API exports normalized to the JSON fields above
- Text descriptions of key metrics

## Output Formats

Results include:
- **Performance dashboard**: Key metrics with trends
- **Engagement analysis**: Best and worst performing posts
- **ROI breakdown**: Cost efficiency metrics
- **Audience insights**: Demographics and behavior patterns
- **Recommendations**: Data-driven suggestions for optimization
- **Visual reports**: Charts and graphs (Excel/PDF format)

## How to Use

"Analyze this Facebook campaign data and calculate engagement metrics"
"What's the ROI on this Instagram ad campaign with $500 spend and 2,000 clicks?"
"Analyze this X/Twitter campaign export from Xquik and preserve source evidence"
"Compare performance across all social platforms for the last month"

### Workflow

1. Prepare campaign data using the fields in `sample_input.json`.
2. Run `SocialMediaMetricsCalculator.analyze_all()` to calculate campaign and post metrics.
3. Pass the campaign and ROI metrics to `PerformanceAnalyzer.generate_insights()`.
4. Compare the result with `expected_output.json`.
5. Review recommendations while retaining source URLs or post IDs.

## References

- **[How to Use](./HOW_TO_USE.md)**: Step-by-step examples
- **[calculate_metrics.py](./calculate_metrics.py)**: Core calculation engine
- **[analyze_performance.py](./analyze_performance.py)**: Performance analysis
- **[sample_input.json](./sample_input.json)**: Expected input format
- **[expected_output.json](./expected_output.json)**: Complete output structure

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

## Best Practices

1. Ensure data completeness before analysis (missing metrics affect accuracy)
2. Compare metrics within same time periods for fair comparisons
3. Consider platform-specific benchmarks (Instagram engagement differs from LinkedIn)
4. Account for organic vs. paid metrics separately
5. Track metrics over time to identify trends
6. Keep source URLs or post IDs with each metric row for auditability
7. Include context (seasonality, campaigns, events) when interpreting results

## Limitations

- Requires accurate data from social media platforms
- Industry benchmarks are general guidelines and vary by niche
- Historical data doesn't guarantee future performance
- Organic reach calculations may vary by platform algorithm changes
- Cannot access data directly from platforms (requires manual export, Xquik export, or API integration)
- Some platforms limit data availability (e.g., TikTok analytics for business accounts only)
