import pandas as pd


LANDING_URLS = [
    '/home',
    '/lander-1',
    '/lander-2',
    '/lander-3',
    '/lander-4',
    '/lander-5'
]

PRODUCT_MAP = {
    '/the-original-mr-fuzzy': 'Mr. Fuzzy',
    '/the-forever-love-bear': 'Love Bear',
    '/the-birthday-sugar-panda': 'Sugar Panda',
    '/the-hudson-river-mini-bear': 'Mini Bear'
}
PRODUCT_URLS = list(PRODUCT_MAP.keys())


def _add_next_stage(df_pageviews, base, urls, previous_stage, new_stage, keep_url=False):
    previous_id = f'{previous_stage}_pageview_id'
    next_stage = df_pageviews[
        df_pageviews['pageview_url'].isin(urls)
    ].merge(
        base[['website_session_id', previous_stage, previous_id]],
        on='website_session_id',
        how='inner'
    )

    is_after = (
        (next_stage['created_at'] > next_stage[previous_stage])
        | (
            next_stage['created_at'].eq(next_stage[previous_stage])
            & next_stage['website_pageview_id'].gt(next_stage[previous_id])
        )
    )
    next_stage = next_stage[next_stage[previous_stage].notna() & is_after]
    next_stage = (
        next_stage
        .sort_values(['website_session_id', 'created_at', 'website_pageview_id'])
        .drop_duplicates('website_session_id', keep='first')
    )

    cols = ['website_session_id', 'created_at', 'website_pageview_id']
    rename = {
        'created_at': new_stage,
        'website_pageview_id': f'{new_stage}_pageview_id'
    }
    if keep_url:
        cols.append('pageview_url')
        rename['pageview_url'] = f'{new_stage}_url'

    return base.merge(
        next_stage[cols].rename(columns=rename),
        on='website_session_id',
        how='left',
        validate='one_to_one'
    )


def ordered_funnel(df_sessions, df_pageviews):
    """Build one FY2013/FY2014 row per session with sequential event matches."""
    session_scope = (
        df_sessions[
            df_sessions['created_at'].dt.year.isin(
                [2013, 2014]
            )
        ][[
            'website_session_id',
            'created_at'
        ]]
        .rename(
            columns={'created_at': 'session_created_at'}
        )
    )

    session_scope['year'] = (
        session_scope['session_created_at'].dt.year
    )

    first_page = (
        df_pageviews
        .sort_values([
            'website_session_id',
            'created_at',
            'website_pageview_id'
        ])
        .drop_duplicates(
            'website_session_id',
            keep='first'
        )[[
            'website_session_id',
            'website_pageview_id',
            'created_at',
            'pageview_url'
        ]]
        .rename(columns={
            'website_pageview_id': 'landing_at_pageview_id',
            'created_at': 'landing_at',
            'pageview_url': 'landing_url'
        })
    )

    first_page.loc[
        ~first_page['landing_url'].isin(LANDING_URLS),
        'landing_at'
    ] = pd.NaT
    first_page.loc[
        ~first_page['landing_url'].isin(LANDING_URLS),
        'landing_at_pageview_id'
    ] = pd.NA

    stage_time = session_scope.merge(
        first_page,
        on='website_session_id',
        how='left'
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=['/products'],
        previous_stage='landing_at',
        new_stage='listing_at'
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=PRODUCT_URLS,
        previous_stage='listing_at',
        new_stage='product_at',
        keep_url=True
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=['/cart'],
        previous_stage='product_at',
        new_stage='cart_at'
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=['/shipping'],
        previous_stage='cart_at',
        new_stage='shipping_at'
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=['/billing', '/billing-2'],
        previous_stage='shipping_at',
        new_stage='billing_at'
    )

    stage_time = _add_next_stage(
        df_pageviews,
        stage_time,
        urls=['/thank-you-for-your-order'],
        previous_stage='billing_at',
        new_stage='purchase_at'
    )

    stage_time['product'] = stage_time['product_at_url'].map(PRODUCT_MAP)
    stage_time['reached_landing'] = stage_time['landing_at'].notna()
    stage_time['reached_listing'] = stage_time['listing_at'].notna()
    stage_time['reached_product'] = stage_time['product_at'].notna()
    stage_time['reached_cart'] = stage_time['cart_at'].notna()
    stage_time['reached_shipping'] = stage_time['shipping_at'].notna()
    stage_time['reached_billing'] = stage_time['billing_at'].notna()
    stage_time['reached_purchase'] = stage_time['purchase_at'].notna()
    return stage_time
