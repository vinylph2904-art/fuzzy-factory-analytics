# Data dictionary

| CSV | One row per | Primary key | Main fields |
|---|---|---|---|
| `website_sessions` | Website session | `website_session_id` | Start time, `user_id`, `is_repeat_session`, `device_type`, UTM fields, HTTP referrer |
| `website_pageviews` | Pageview event | `website_pageview_id` | Event time, session ID, URL |
| `orders` | Order | `order_id` | Order time, session and user IDs, primary product, items purchased, price and COGS |
| `order_items` | Item sold | `order_item_id` | Sale time, order ID, product ID, primary-item flag, item price and COGS |
| `order_item_refunds` | Refund record | `order_item_refund_id` | Refund record time, item and order IDs, refund amount |
| `products` | Product | `product_id` | Recorded product timestamp and name |

All files use `created_at`, with the event type described above. Prices, costs and refunds are in USD. The order date anchors business-period metrics. The session date anchors acquisition and funnel cohorts. Refund quality uses the original sale cohort. Product metadata and first observed sale or pageview can have different dates.

Join pageviews and orders to sessions on `website_session_id`. Join items to orders on `order_id`, items to products on `product_id`, and refunds to items on `order_item_id`. Aggregate child rows before joining them to a parent-grain metric. Use the pageview ID to break same-timestamp ties in the ordered funnel.
