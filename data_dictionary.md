## 📘 DATA DICTIONARY — Detailed Version

### 🟦 Table: media
Field	Description
media_id	Unique identifier of the media object (post or reel) provided by Instagram. Acts as the logical primary key.
media_type	Type of media published (e.g., IMAGE, VIDEO, CAROUSEL, REEL).
caption	Text caption associated with the media content.
permalink	Permanent URL pointing to the media on Instagram.
timestamp	Original publication date and time of the media content.
collected_at	Timestamp indicating when the data was collected by the ETL pipeline.

### 🟦 Table: media_insights
Field	Description
media_id	Identifier linking the metric to a specific media item. Foreign key referencing media.media_id.
metric_name	Name of the performance metric (e.g., impressions, reach, likes, comments, saves, shares).
metric_value	Numeric value of the metric for the given date.
metric_date	Date the metric value refers to (used for historical tracking).
collected_at	Timestamp indicating when the metric was retrieved from the API.

### 🟦 Table: account_insights
Field	Description
metric_name	Name of the account-level metric (e.g., impressions, reach, profile_views).
metric_value	Numeric value of the account-level metric for the given date.
metric_date	Date the metric value refers to.
collected_at	Timestamp indicating when the metric was collected by the pipeline.

### 🟦 Table: followers_daily
Field	Description
date	Calendar date of the follower count snapshot.
followers	Total number of followers recorded for the account on the given date.
collected_at	Timestamp indicating when the follower count was collected.

---

## 📘 DATA DICTIONARY — Objective Version

### 🟦 Table: media
Field	Description
media_id	Unique identifier of the Instagram post or reel.
media_type	Type of published content (IMAGE, VIDEO, CAROUSEL, REEL).
caption	Caption text of the media content.
permalink	Direct URL to the Instagram media.
timestamp	Original publish date and time.
collected_at	Date and time when the record was collected by the ETL.

### 🟦 Table: media_insights
Field	Description
media_id	Identifier of the related media item.
metric_name	Name of the performance metric.
metric_value	Metric value for the given date.
metric_date	Date the metric refers to.
collected_at	Date and time when the metric was collected.

### 🟦 Table: account_insights
Field	Description
metric_name	Name of the account-level metric.
metric_value	Metric value for the given date.
metric_date	Date the metric refers to.
collected_at	Date and time when the metric was collected.

### 🟦 Table: followers_daily
Field	Description
date	Date of the follower count snapshot.
followers	Total followers on the given date.
collected_at	Date and time when the snapshot was collected.