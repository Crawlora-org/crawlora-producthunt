from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelProducthuntSearchResponseDoc = TypedDict('ModelProducthuntSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntSearchDataDoc],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntSearchDataDoc = TypedDict('ModelProducthuntSearchDataDoc', {
    'aggregations': NotRequired[ModelProducthuntSearchAggregationsDoc],
    'edges': NotRequired[list[ModelProducthuntSearchEdgeDoc]],
    'pageInfo': NotRequired[ModelProducthuntSearchPageInfoDoc],
    'pagesCount': NotRequired[int],
}, total=False)

ModelProducthuntSearchPageInfoDoc = TypedDict('ModelProducthuntSearchPageInfoDoc', {
    'hasNextPage': NotRequired[bool],
    'hasPreviousPage': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

ModelProducthuntSearchEdgeDoc = TypedDict('ModelProducthuntSearchEdgeDoc', {
    'node': NotRequired[dict[str, Any]],
}, total=False)

ModelProducthuntSearchAggregationsDoc = TypedDict('ModelProducthuntSearchAggregationsDoc', {
    'topics': NotRequired[list[ModelProducthuntSearchTopicDoc]],
}, total=False)

ModelProducthuntSearchTopicDoc = TypedDict('ModelProducthuntSearchTopicDoc', {
    'count': NotRequired[int],
    'topic': NotRequired[dict[str, Any]],
}, total=False)

ModelProducthuntReviewsResponseDoc = TypedDict('ModelProducthuntReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductDetailedReviewsPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewsPage = TypedDict('ModelProducthuntProductDetailedReviewsPage', {
    'connection': NotRequired[str],
    'detailed_review': NotRequired[dict[str, Any]],
    'detailed_reviews_count': NotRequired[int],
    'end_cursor': NotRequired[str],
    'founder_detailed_reviews_count': NotRequired[int],
    'has_next_page': NotRequired[bool],
    'is_maker': NotRequired[bool],
    'is_trashed': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntProductDetailedReview]],
    'name': NotRequired[str],
    'other_detailed_reviews_count': NotRequired[int],
    'product_id': NotRequired[str],
    'raw_page_info': NotRequired[dict[str, Any]],
    'reviews_count': NotRequired[int],
    'reviews_rating': NotRequired[float],
    'reviews_recent_rating': NotRequired[float],
    'slug': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntProductDetailedReview = TypedDict('ModelProducthuntProductDetailedReview', {
    'alternative_products': NotRequired[list[ModelProducthuntProductDetailedReviewProduct]],
    'alternatives_feedback': NotRequired[str],
    'can_destroy': NotRequired[bool],
    'can_moderate': NotRequired[bool],
    'can_reply': NotRequired[bool],
    'can_update': NotRequired[bool],
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'customization_rating': NotRequired[int],
    'ease_of_use_rating': NotRequired[int],
    'follow_product': NotRequired[ModelProducthuntProductDetailedReviewFollowProduct],
    'from_post': NotRequired[ModelProducthuntProductDetailedReviewPost],
    'has_voted': NotRequired[bool],
    'id': NotRequired[str],
    'impression_count': NotRequired[int],
    'is_hidden': NotRequired[bool],
    'llm_content_quality_grade': NotRequired[str],
    'llm_content_quality_reason': NotRequired[str],
    'negative_feedback': NotRequired[str],
    'overall_experience': NotRequired[str],
    'overall_rating': NotRequired[int],
    'positive_feedback': NotRequired[str],
    'product': NotRequired[ModelProducthuntProductDetailedReviewProduct],
    'question_answers': NotRequired[list[ModelProducthuntProductDetailedReviewQuestionAnswer]],
    'reliability_rating': NotRequired[int],
    'review_type': NotRequired[str],
    'selected_cons': NotRequired[list[ModelProducthuntProductDetailedReviewTag]],
    'selected_pros': NotRequired[list[ModelProducthuntProductDetailedReviewTag]],
    'status': NotRequired[str],
    'threads_end_cursor': NotRequired[str],
    'threads_has_next_page': NotRequired[bool],
    'threads_total_count': NotRequired[int],
    'user': NotRequired[ModelProducthuntProductDetailedReviewUser],
    'value_for_money_rating': NotRequired[int],
    'votes_count': NotRequired[int],
}, total=False)

ModelProducthuntProductDetailedReviewUser = TypedDict('ModelProducthuntProductDetailedReviewUser', {
    'avatar_url': NotRequired[str],
    'headline': NotRequired[str],
    'id': NotRequired[str],
    'is_account_verified': NotRequired[bool],
    'is_ambassador': NotRequired[bool],
    'is_followed': NotRequired[bool],
    'name': NotRequired[str],
    'reviews_count': NotRequired[int],
    'selected_byline_product': NotRequired[ModelProducthuntProductDetailedReviewProduct],
    'top_hunter_badge': NotRequired[dict[str, Any]],
    'top_launch_badge': NotRequired[dict[str, Any]],
    'top_product_badge': NotRequired[dict[str, Any]],
    'username': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewProduct = TypedDict('ModelProducthuntProductDetailedReviewProduct', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewTag = TypedDict('ModelProducthuntProductDetailedReviewTag', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewQuestionAnswer = TypedDict('ModelProducthuntProductDetailedReviewQuestionAnswer', {
    'answer': NotRequired[str],
    'id': NotRequired[str],
    'question': NotRequired[str],
    'question_id': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewPost = TypedDict('ModelProducthuntProductDetailedReviewPost', {
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'id': NotRequired[str],
    'is_top_launch': NotRequired[bool],
    'latest_score': NotRequired[int],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'product_is_top_product': NotRequired[bool],
    'product_slug': NotRequired[str],
    'product_state': NotRequired[str],
    'slug': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryListBadge = TypedDict('ModelProducthuntProductCategoryListBadge', {
    'category': NotRequired[str],
    'date': NotRequired[str],
    'id': NotRequired[str],
    'period': NotRequired[str],
    'position': NotRequired[int],
    'post_id': NotRequired[str],
    'post_name': NotRequired[str],
    'post_slug': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelProducthuntProductDetailedReviewFollowProduct = TypedDict('ModelProducthuntProductDetailedReviewFollowProduct', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntMakersResponseDoc = TypedDict('ModelProducthuntMakersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductMakersPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductMakersPage = TypedDict('ModelProducthuntProductMakersPage', {
    'can_claim': NotRequired[bool],
    'connection': NotRequired[str],
    'end_cursor': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'is_claimed': NotRequired[bool],
    'is_trashed': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntProductMaker]],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'raw_page_info': NotRequired[dict[str, Any]],
    'slug': NotRequired[str],
    'total_count': NotRequired[int],
    'viewer_pending_team_request': NotRequired[dict[str, Any]],
}, total=False)

ModelProducthuntProductMaker = TypedDict('ModelProducthuntProductMaker', {
    'avatar_url': NotRequired[str],
    'followers_count': NotRequired[int],
    'headline': NotRequired[str],
    'id': NotRequired[str],
    'is_followed': NotRequired[bool],
    'made_posts': NotRequired[list[ModelProducthuntProductMakerPost]],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelProducthuntProductMakerPost = TypedDict('ModelProducthuntProductMakerPost', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'product_slug': NotRequired[str],
    'product_state': NotRequired[str],
    'slug': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
}, total=False)

ModelProducthuntLaunchesResponseDoc = TypedDict('ModelProducthuntLaunchesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductLaunchesPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductLaunchesPage = TypedDict('ModelProducthuntProductLaunchesPage', {
    'connection': NotRequired[str],
    'end_cursor': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntProductAboutPost]],
    'name': NotRequired[str],
    'order': NotRequired[str],
    'product_id': NotRequired[str],
    'raw_page_info': NotRequired[dict[str, Any]],
    'slug': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntProductAboutPost = TypedDict('ModelProducthuntProductAboutPost', {
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'daily_rank': NotRequired[int],
    'disabled_when_scheduled': NotRequired[bool],
    'embargo_preview_at': NotRequired[str],
    'featured_at': NotRequired[str],
    'has_voted': NotRequired[bool],
    'hide_votes_count': NotRequired[bool],
    'id': NotRequired[str],
    'latest_score': NotRequired[int],
    'launch_day_score': NotRequired[int],
    'monthly_rank': NotRequired[int],
    'name': NotRequired[str],
    'product': NotRequired[ModelProducthuntLeaderboardProductRef],
    'product_state': NotRequired[str],
    'randomization_status': NotRequired[ModelProducthuntLeaderboardRandomizationStatus],
    'redirect_to_product': NotRequired[ModelProducthuntLeaderboardProductRef],
    'shortened_url': NotRequired[str],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
    'updated_at': NotRequired[str],
    'weekly_rank': NotRequired[int],
}, total=False)

ModelProducthuntLeaderboardProductRef = TypedDict('ModelProducthuntLeaderboardProductRef', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'is_top_product': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardRandomizationStatus = TypedDict('ModelProducthuntLeaderboardRandomizationStatus', {
    'active': NotRequired[bool],
    'next_transition_at': NotRequired[str],
    'random_day': NotRequired[bool],
    'randomize_order': NotRequired[bool],
}, total=False)

ModelProducthuntCustomersResponseDoc = TypedDict('ModelProducthuntCustomersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductCustomersPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductCustomersPage = TypedDict('ModelProducthuntProductCustomersPage', {
    'connection': NotRequired[str],
    'end_cursor': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntProductCategoryListProduct]],
    'name': NotRequired[str],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'pages_count': NotRequired[int],
    'product_id': NotRequired[str],
    'raw_page_info': NotRequired[dict[str, Any]],
    'slug': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntProductCategoryListProduct = TypedDict('ModelProducthuntProductCategoryListProduct', {
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'categories': NotRequired[list[ModelProducthuntProductCategoryRef]],
    'detailed_reviews_count': NotRequired[int],
    'followers_count': NotRequired[int],
    'founder_reviews_count': NotRequired[int],
    'founder_shoutouts': NotRequired[list[ModelProducthuntProductCategoryFounderShoutout]],
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'is_top_product': NotRequired[bool],
    'latest_launch': NotRequired[ModelProducthuntProductCategoryLatestLaunch],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'posts_count': NotRequired[int],
    'reviews_count': NotRequired[int],
    'reviews_rating': NotRequired[float],
    'slug': NotRequired[str],
    'structured_data': NotRequired[ModelProducthuntProductAlternativeStructuredData],
    'tagline': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelProducthuntProductAlternativeStructuredData = TypedDict('ModelProducthuntProductAlternativeStructuredData', {
    'application_category': NotRequired[str],
    'context': NotRequired[str],
    'date_modified': NotRequired[str],
    'date_published': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'operating_system': NotRequired[str],
    'screenshot': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryLatestLaunch = TypedDict('ModelProducthuntProductCategoryLatestLaunch', {
    'id': NotRequired[str],
    'scheduled_at': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryFounderShoutout = TypedDict('ModelProducthuntProductCategoryFounderShoutout', {
    'from_post': NotRequired[ModelProducthuntProductCategoryFounderPost],
    'id': NotRequired[str],
    'product_id': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryFounderPost = TypedDict('ModelProducthuntProductCategoryFounderPost', {
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'product_slug': NotRequired[str],
    'product_state': NotRequired[str],
    'slug': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryRef = TypedDict('ModelProducthuntProductCategoryRef', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntAlternativesResponseDoc = TypedDict('ModelProducthuntAlternativesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductAlternativesPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductAlternativesPage = TypedDict('ModelProducthuntProductAlternativesPage', {
    'alternative_tags': NotRequired[list[ModelProducthuntProductAlternativeTag]],
    'alternatives_markdown_description': NotRequired[str],
    'categories': NotRequired[list[str]],
    'discussions': NotRequired[list[ModelProducthuntProductAlternativeDiscussion]],
    'discussions_has_next_page': NotRequired[bool],
    'end_cursor': NotRequired[str],
    'followers_count': NotRequired[int],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntProductAlternativeItem]],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'slug': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntProductAlternativeItem = TypedDict('ModelProducthuntProductAlternativeItem', {
    'category_score': NotRequired[float],
    'category_weight': NotRequired[float],
    'combined_score': NotRequired[float],
    'embedding_score': NotRequired[float],
    'embedding_weight': NotRequired[float],
    'id': NotRequired[str],
    'product': NotRequired[ModelProducthuntProductAlternativeProduct],
    'rating_score': NotRequired[float],
    'rating_weight': NotRequired[float],
}, total=False)

ModelProducthuntProductAlternativeProduct = TypedDict('ModelProducthuntProductAlternativeProduct', {
    'badges': NotRequired[list[ModelProducthuntProductAlternativeBadge]],
    'categories': NotRequired[list[str]],
    'followers_count': NotRequired[int],
    'id': NotRequired[str],
    'is_subscribed': NotRequired[bool],
    'is_top_product': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'reviews_count': NotRequired[int],
    'reviews_rating': NotRequired[float],
    'slug': NotRequired[str],
    'structured_data': NotRequired[ModelProducthuntProductAlternativeStructuredData],
    'tagline': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelProducthuntProductAlternativeBadge = TypedDict('ModelProducthuntProductAlternativeBadge', {
    'date': NotRequired[str],
    'id': NotRequired[str],
    'period': NotRequired[str],
    'position': NotRequired[int],
    'post_name': NotRequired[str],
    'post_slug': NotRequired[str],
}, total=False)

ModelProducthuntProductAlternativeDiscussion = TypedDict('ModelProducthuntProductAlternativeDiscussion', {
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'description_preview': NotRequired[str],
    'has_voted': NotRequired[bool],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'pinned': NotRequired[bool],
    'primary_forum': NotRequired[ModelProducthuntProductAlternativeDiscussionForum],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'user': NotRequired[ModelProducthuntProductAlternativeDiscussionUser],
    'votes_count': NotRequired[int],
}, total=False)

ModelProducthuntProductAlternativeDiscussionUser = TypedDict('ModelProducthuntProductAlternativeDiscussionUser', {
    'avatar_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelProducthuntProductAlternativeDiscussionForum = TypedDict('ModelProducthuntProductAlternativeDiscussionForum', {
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'subject_id': NotRequired[str],
    'subject_name': NotRequired[str],
}, total=False)

ModelProducthuntProductAlternativeTag = TypedDict('ModelProducthuntProductAlternativeTag', {
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelProducthuntAboutResponseDoc = TypedDict('ModelProducthuntAboutResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductAboutPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutPage = TypedDict('ModelProducthuntProductAboutPage', {
    'ad': NotRequired[ModelProducthuntProductAboutAd],
    'launch': NotRequired[ModelProducthuntProductAboutLaunch],
    'page_variant_typename': NotRequired[str],
    'product': NotRequired[ModelProducthuntProductAboutProduct],
    'product_id': NotRequired[str],
    'viewer': NotRequired[ModelProducthuntProductAboutViewer],
}, total=False)

ModelProducthuntProductAboutViewer = TypedDict('ModelProducthuntProductAboutViewer', {
    'is_featured_post_maker': NotRequired[bool],
    'recent_launch': NotRequired[dict[str, Any]],
}, total=False)

ModelProducthuntProductAboutProduct = TypedDict('ModelProducthuntProductAboutProduct', {
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'detailed_review': NotRequired[dict[str, Any]],
    'discussion_forum': NotRequired[ModelProducthuntProductAboutDiscussionForum],
    'followers_count': NotRequired[int],
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'latest_launch': NotRequired[ModelProducthuntProductAboutLatestLaunch],
    'logo_uuid': NotRequired[str],
    'media': NotRequired[list[ModelProducthuntProductAboutMedia]],
    'name': NotRequired[str],
    'page_variant': NotRequired[ModelProducthuntProductAboutPageVariant],
    'posts': NotRequired[list[ModelProducthuntProductAboutPost]],
    'posts_count': NotRequired[int],
    'pro_con_tags': NotRequired[list[ModelProducthuntProductDetailedReviewTag]],
    'review_questions': NotRequired[list[ModelProducthuntProductAboutReviewQuestion]],
    'reviews_rating': NotRequired[float],
    'screenshots': NotRequired[list[ModelProducthuntProductAboutScreenshot]],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutScreenshot = TypedDict('ModelProducthuntProductAboutScreenshot', {
    'id': NotRequired[str],
    'image_uuid': NotRequired[str],
    'media_type': NotRequired[str],
    'original_height': NotRequired[int],
    'original_width': NotRequired[int],
}, total=False)

ModelProducthuntProductAboutReviewQuestion = TypedDict('ModelProducthuntProductAboutReviewQuestion', {
    'category': NotRequired[str],
    'id': NotRequired[str],
    'question': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutPageVariant = TypedDict('ModelProducthuntProductAboutPageVariant', {
    'launch_id': NotRequired[str],
    'typename': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutMedia = TypedDict('ModelProducthuntProductAboutMedia', {
    'id': NotRequired[str],
    'image_uuid': NotRequired[str],
    'interactive_demo_id': NotRequired[str],
    'interactive_demo_type': NotRequired[str],
    'media_type': NotRequired[str],
    'original_height': NotRequired[int],
    'original_width': NotRequired[int],
    'platform': NotRequired[str],
    'thumbnail_height': NotRequired[int],
    'thumbnail_width': NotRequired[int],
    'url': NotRequired[str],
    'video_id': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutLatestLaunch = TypedDict('ModelProducthuntProductAboutLatestLaunch', {
    'id': NotRequired[str],
    'is_maker': NotRequired[bool],
    'launch_number': NotRequired[int],
    'launched_this_week': NotRequired[bool],
    'launching_today': NotRequired[bool],
    'name': NotRequired[str],
    'product_state': NotRequired[str],
    'scheduled_at': NotRequired[str],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutDiscussionForum = TypedDict('ModelProducthuntProductAboutDiscussionForum', {
    'id': NotRequired[str],
    'path': NotRequired[str],
    'threads': NotRequired[list[ModelProducthuntProductAboutDiscussionThread]],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntProductAboutDiscussionThread = TypedDict('ModelProducthuntProductAboutDiscussionThread', {
    'commentable_id': NotRequired[str],
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'description_preview': NotRequired[str],
    'forum': NotRequired[ModelProducthuntProductAboutForumRef],
    'has_voted': NotRequired[bool],
    'id': NotRequired[str],
    'is_featured': NotRequired[bool],
    'is_pinned': NotRequired[bool],
    'path': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'user': NotRequired[ModelProducthuntProductCategoryUser],
    'votes_count': NotRequired[int],
}, total=False)

ModelProducthuntProductCategoryUser = TypedDict('ModelProducthuntProductCategoryUser', {
    'avatar_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutForumRef = TypedDict('ModelProducthuntProductAboutForumRef', {
    'id': NotRequired[str],
    'path': NotRequired[str],
    'slug': NotRequired[str],
    'subject': NotRequired[ModelProducthuntProductAboutForumSubject],
}, total=False)

ModelProducthuntProductAboutForumSubject = TypedDict('ModelProducthuntProductAboutForumSubject', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutLaunch = TypedDict('ModelProducthuntProductAboutLaunch', {
    'ad1': NotRequired[ModelProducthuntProductAboutGhostAd],
    'ad2': NotRequired[ModelProducthuntProductAboutGhostAd],
    'badges': NotRequired[list[ModelProducthuntProductCategoryListBadge]],
    'can_deputy_manage': NotRequired[bool],
    'can_manage': NotRequired[bool],
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'daily_rank': NotRequired[int],
    'description': NotRequired[str],
    'detailed_reviews': NotRequired[list[ModelProducthuntProductAboutShoutout]],
    'disabled_when_scheduled': NotRequired[bool],
    'embargo_preview_at': NotRequired[str],
    'featured': NotRequired[bool],
    'featured_at': NotRequired[str],
    'has_voted': NotRequired[bool],
    'hide_votes_count': NotRequired[bool],
    'id': NotRequired[str],
    'is_archived': NotRequired[bool],
    'is_available': NotRequired[bool],
    'is_hunter': NotRequired[bool],
    'is_maker': NotRequired[bool],
    'is_top_launch': NotRequired[bool],
    'latest_score': NotRequired[int],
    'launch_day_score': NotRequired[int],
    'launch_number': NotRequired[int],
    'launch_state': NotRequired[str],
    'launched_this_week': NotRequired[bool],
    'launching_today': NotRequired[bool],
    'links': NotRequired[list[ModelProducthuntProductAboutLink]],
    'makers': NotRequired[list[ModelProducthuntProductAboutUser]],
    'media': NotRequired[list[ModelProducthuntProductAboutMedia]],
    'meta': NotRequired[ModelProducthuntProductAboutMeta],
    'moderation_reason': NotRequired[str],
    'name': NotRequired[str],
    'pricing_type': NotRequired[str],
    'primary_link': NotRequired[ModelProducthuntProductAboutPrimaryLink],
    'product': NotRequired[ModelProducthuntProductAboutLaunchProduct],
    'product_state': NotRequired[str],
    'promo': NotRequired[dict[str, Any]],
    'redirect_to_product': NotRequired[ModelProducthuntLeaderboardProductRef],
    'scheduled_at': NotRequired[str],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
    'topics': NotRequired[list[ModelProducthuntProductCategoryRef]],
    'trashed_at': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'user': NotRequired[ModelProducthuntProductAboutUser],
    'weekly_rank': NotRequired[int],
}, total=False)

ModelProducthuntProductAboutUser = TypedDict('ModelProducthuntProductAboutUser', {
    'avatar_url': NotRequired[str],
    'headline': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutLaunchProduct = TypedDict('ModelProducthuntProductAboutLaunchProduct', {
    'can_claim': NotRequired[bool],
    'can_edit': NotRequired[bool],
    'clean_url': NotRequired[str],
    'detailed_review': NotRequired[dict[str, Any]],
    'first_launch': NotRequired[bool],
    'id': NotRequired[str],
    'is_claimed': NotRequired[bool],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'is_top_product': NotRequired[bool],
    'is_viewer_team_member': NotRequired[dict[str, Any]],
    'latest_launch': NotRequired[ModelProducthuntProductAboutLaunchFlags],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'posts_count': NotRequired[int],
    'pro_con_tags': NotRequired[list[ModelProducthuntProductDetailedReviewTag]],
    'review_questions': NotRequired[list[ModelProducthuntProductAboutReviewQuestion]],
    'reviews_rating': NotRequired[float],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'twitter_url': NotRequired[str],
    'viewer_pending_team_request': NotRequired[dict[str, Any]],
    'website_domain': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutLaunchFlags = TypedDict('ModelProducthuntProductAboutLaunchFlags', {
    'id': NotRequired[str],
    'launched_this_week': NotRequired[bool],
    'launching_today': NotRequired[bool],
}, total=False)

ModelProducthuntProductAboutPrimaryLink = TypedDict('ModelProducthuntProductAboutPrimaryLink', {
    'id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutMeta = TypedDict('ModelProducthuntProductAboutMeta', {
    'title': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutLink = TypedDict('ModelProducthuntProductAboutLink', {
    'devices': NotRequired[list[str]],
    'id': NotRequired[str],
    'redirect_path': NotRequired[str],
    'store_name': NotRequired[str],
    'website_name': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutShoutout = TypedDict('ModelProducthuntProductAboutShoutout', {
    'alternative_products': NotRequired[list[ModelProducthuntProductAboutMentionedProduct]],
    'id': NotRequired[str],
    'product': NotRequired[ModelProducthuntProductAboutMentionedProduct],
    'shoutout_note': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutMentionedProduct = TypedDict('ModelProducthuntProductAboutMentionedProduct', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutGhostAd = TypedDict('ModelProducthuntProductAboutGhostAd', {
    'id': NotRequired[str],
    'subject': NotRequired[str],
}, total=False)

ModelProducthuntProductAboutAd = TypedDict('ModelProducthuntProductAboutAd', {
    'channel_kind': NotRequired[str],
    'id': NotRequired[str],
    'large_asset_uuid': NotRequired[str],
    'name': NotRequired[str],
    'small_asset_uuid': NotRequired[str],
    'subject': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_uuid': NotRequired[str],
    'url': NotRequired[str],
    'variation_id': NotRequired[str],
}, total=False)

ModelProducthuntProductResponseDoc = TypedDict('ModelProducthuntProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProduct],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProduct = TypedDict('ModelProducthuntProduct', {
    'categories': NotRequired[list[str]],
    'daily_rank': NotRequired[int],
    'date_published': NotRequired[str],
    'description': NotRequired[str],
    'followers_count': NotRequired[int],
    'id': NotRequired[str],
    'monthly_rank': NotRequired[int],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'similar_products': NotRequired[list[ModelProducthuntSimilarProduct]],
    'social_links': NotRequired[list[str]],
    'tagline': NotRequired[str],
    'website': NotRequired[str],
    'weekly_rank': NotRequired[int],
}, total=False)

ModelProducthuntSimilarProduct = TypedDict('ModelProducthuntSimilarProduct', {
    'categories': NotRequired[list[str]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
}, total=False)

ModelProducthuntLeaderboardResponseDoc = TypedDict('ModelProducthuntLeaderboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntLeaderboardPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardPage = TypedDict('ModelProducthuntLeaderboardPage', {
    'connection': NotRequired[str],
    'day': NotRequired[int],
    'end_cursor': NotRequired[str],
    'featured': NotRequired[bool],
    'golden_kitty_years': NotRequired[list[int]],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[ModelProducthuntLeaderboardItem]],
    'month': NotRequired[int],
    'order': NotRequired[str],
    'raw_page_info': NotRequired[dict[str, Any]],
    'scope': NotRequired[str],
    'total_count': NotRequired[int],
    'week': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelProducthuntLeaderboardItem = TypedDict('ModelProducthuntLeaderboardItem', {
    'ad': NotRequired[ModelProducthuntLeaderboardAdItem],
    'ghost_ad': NotRequired[ModelProducthuntLeaderboardGhostItem],
    'post': NotRequired[ModelProducthuntLeaderboardPostItem],
    'type': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardPostItem = TypedDict('ModelProducthuntLeaderboardPostItem', {
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'daily_rank': NotRequired[int],
    'disabled_when_scheduled': NotRequired[bool],
    'embargo_preview_at': NotRequired[str],
    'featured_at': NotRequired[str],
    'friend_voters_count': NotRequired[int],
    'has_voted': NotRequired[bool],
    'hide_votes_count': NotRequired[bool],
    'id': NotRequired[str],
    'is_subscribed': NotRequired[bool],
    'latest_score': NotRequired[int],
    'launch_day_score': NotRequired[int],
    'monthly_rank': NotRequired[int],
    'name': NotRequired[str],
    'product': NotRequired[ModelProducthuntLeaderboardProductRef],
    'product_state': NotRequired[str],
    'randomization_status': NotRequired[ModelProducthuntLeaderboardRandomizationStatus],
    'scheduled_at': NotRequired[str],
    'shortened_url': NotRequired[str],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_image_uuid': NotRequired[str],
    'topics': NotRequired[list[ModelProducthuntLeaderboardTopic]],
    'updated_at': NotRequired[str],
    'weekly_rank': NotRequired[int],
}, total=False)

ModelProducthuntLeaderboardTopic = TypedDict('ModelProducthuntLeaderboardTopic', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardGhostItem = TypedDict('ModelProducthuntLeaderboardGhostItem', {
    'id': NotRequired[str],
    'subject': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardAdItem = TypedDict('ModelProducthuntLeaderboardAdItem', {
    'channel_kind': NotRequired[str],
    'id': NotRequired[str],
    'large_asset_uuid': NotRequired[str],
    'name': NotRequired[str],
    'post': NotRequired[ModelProducthuntLeaderboardAdPost],
    'small_asset_uuid': NotRequired[str],
    'subject': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_uuid': NotRequired[str],
    'url': NotRequired[str],
    'variation_id': NotRequired[str],
}, total=False)

ModelProducthuntLeaderboardAdPost = TypedDict('ModelProducthuntLeaderboardAdPost', {
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'disabled_when_scheduled': NotRequired[bool],
    'embargo_preview_at': NotRequired[str],
    'featured_at': NotRequired[str],
    'featured_comment': NotRequired[ModelProducthuntProductCategoryAdComment],
    'has_voted': NotRequired[bool],
    'hide_votes_count': NotRequired[bool],
    'id': NotRequired[str],
    'latest_score': NotRequired[int],
    'launch_day_score': NotRequired[int],
    'name': NotRequired[str],
    'product': NotRequired[ModelProducthuntLeaderboardProductRef],
    'randomization_status': NotRequired[ModelProducthuntLeaderboardRandomizationStatus],
    'slug': NotRequired[str],
    'topics': NotRequired[list[ModelProducthuntLeaderboardTopic]],
    'updated_at': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryAdComment = TypedDict('ModelProducthuntProductCategoryAdComment', {
    'body_text': NotRequired[str],
    'id': NotRequired[str],
    'is_pinned': NotRequired[bool],
    'path': NotRequired[str],
    'subject_id': NotRequired[str],
    'user': NotRequired[ModelProducthuntProductCategoryUser],
}, total=False)

ModelProducthuntCategoryProductsResponseDoc = TypedDict('ModelProducthuntCategoryProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductCategoryProductsPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryProductsPage = TypedDict('ModelProducthuntProductCategoryProductsPage', {
    'ai_summary': NotRequired[str],
    'category_tags': NotRequired[list[ModelProducthuntProductAlternativeTag]],
    'connection': NotRequired[str],
    'description': NotRequired[str],
    'end_cursor': NotRequired[str],
    'featured_only': NotRequired[bool],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelProducthuntProductCategoryListProduct]],
    'last_updated_at': NotRequired[str],
    'name': NotRequired[str],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'path': NotRequired[str],
    'slug': NotRequired[str],
    'tags': NotRequired[list[str]],
    'total_count': NotRequired[int],
}, total=False)

ModelProducthuntCategoryResponseDoc = TypedDict('ModelProducthuntCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelProducthuntProductCategoryPage],
    'msg': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryPage = TypedDict('ModelProducthuntProductCategoryPage', {
    'description': NotRequired[str],
    'discussions': NotRequired[list[ModelProducthuntProductAlternativeDiscussion]],
    'discussions_has_next_page': NotRequired[bool],
    'expandable_html': NotRequired[str],
    'hero_products': NotRequired[list[ModelProducthuntProductCategoryHeroProduct]],
    'hero_products_count': NotRequired[int],
    'id': NotRequired[str],
    'last_updated_at': NotRequired[str],
    'meta_title': NotRequired[str],
    'name': NotRequired[str],
    'parent': NotRequired[ModelProducthuntProductCategoryParent],
    'path': NotRequired[str],
    'questions': NotRequired[list[ModelProducthuntProductCategoryQuestion]],
    'raw_relevant_reviews': NotRequired[list[dict[str, Any]]],
    'recent_launches_count': NotRequired[int],
    'recent_summary': NotRequired[ModelProducthuntProductCategoryRecentSummary],
    'reviews_count': NotRequired[int],
    'slug': NotRequired[str],
    'sub_categories': NotRequired[list[ModelProducthuntProductCategoryRef]],
    'targeted_ad': NotRequired[ModelProducthuntProductCategoryAd],
}, total=False)

ModelProducthuntProductCategoryAd = TypedDict('ModelProducthuntProductCategoryAd', {
    'channel_kind': NotRequired[str],
    'id': NotRequired[str],
    'large_asset_uuid': NotRequired[str],
    'name': NotRequired[str],
    'post': NotRequired[ModelProducthuntProductCategoryAdPost],
    'small_asset_uuid': NotRequired[str],
    'subject': NotRequired[str],
    'tagline': NotRequired[str],
    'thumbnail_uuid': NotRequired[str],
    'url': NotRequired[str],
    'variation_id': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryAdPost = TypedDict('ModelProducthuntProductCategoryAdPost', {
    'comments_count': NotRequired[int],
    'created_at': NotRequired[str],
    'disabled_when_scheduled': NotRequired[bool],
    'embargo_preview_at': NotRequired[str],
    'featured_at': NotRequired[str],
    'featured_comment': NotRequired[ModelProducthuntProductCategoryAdComment],
    'has_voted': NotRequired[bool],
    'hide_votes_count': NotRequired[bool],
    'id': NotRequired[str],
    'latest_score': NotRequired[int],
    'launch_day_score': NotRequired[int],
    'name': NotRequired[str],
    'product_id': NotRequired[str],
    'product_slug': NotRequired[str],
    'product_subscribed': NotRequired[bool],
    'randomization_status': NotRequired[ModelProducthuntProductCategoryRandomizationStatus],
    'slug': NotRequired[str],
    'topics': NotRequired[list[ModelProducthuntProductCategoryTopic]],
    'updated_at': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryTopic = TypedDict('ModelProducthuntProductCategoryTopic', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryRandomizationStatus = TypedDict('ModelProducthuntProductCategoryRandomizationStatus', {
    'active': NotRequired[bool],
    'next_transition_at': NotRequired[str],
    'random_day': NotRequired[bool],
}, total=False)

ModelProducthuntProductCategoryRecentSummary = TypedDict('ModelProducthuntProductCategoryRecentSummary', {
    'products': NotRequired[list[ModelProducthuntProductCategorySummaryProduct]],
    'summary': NotRequired[str],
}, total=False)

ModelProducthuntProductCategorySummaryProduct = TypedDict('ModelProducthuntProductCategorySummaryProduct', {
    'badges': NotRequired[list[ModelProducthuntProductAlternativeBadge]],
    'categories': NotRequired[list[ModelProducthuntProductCategoryRef]],
    'followers_count': NotRequired[int],
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'is_subscribed': NotRequired[bool],
    'is_top_product': NotRequired[bool],
    'latest_launch': NotRequired[ModelProducthuntProductCategoryLatestLaunch],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
    'reviews_count': NotRequired[int],
    'reviews_rating': NotRequired[float],
    'slug': NotRequired[str],
    'tagline': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelProducthuntProductCategoryQuestion = TypedDict('ModelProducthuntProductCategoryQuestion', {
    'body': NotRequired[ModelProducthuntProductCategoryMarkdown],
    'id': NotRequired[str],
    'top_answer': NotRequired[ModelProducthuntProductCategoryAnswer],
}, total=False)

ModelProducthuntProductCategoryAnswer = TypedDict('ModelProducthuntProductCategoryAnswer', {
    'body': NotRequired[ModelProducthuntProductCategoryMarkdown],
    'id': NotRequired[str],
    'sources': NotRequired[list[ModelProducthuntProductCategorySource]],
}, total=False)

ModelProducthuntProductCategorySource = TypedDict('ModelProducthuntProductCategorySource', {
    'badges': NotRequired[list[str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'subject_id': NotRequired[str],
    'type': NotRequired[str],
    'user': NotRequired[ModelProducthuntProductCategoryUser],
    'visible_at': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryMarkdown = TypedDict('ModelProducthuntProductCategoryMarkdown', {
    'markdown': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelProducthuntProductCategoryParent = TypedDict('ModelProducthuntProductCategoryParent', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'sub_categories': NotRequired[list[ModelProducthuntProductCategoryRef]],
}, total=False)

ModelProducthuntProductCategoryHeroProduct = TypedDict('ModelProducthuntProductCategoryHeroProduct', {
    'id': NotRequired[str],
    'is_no_longer_online': NotRequired[bool],
    'logo_uuid': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ProducthuntCategoryResponse = ModelProducthuntCategoryResponseDoc
ProducthuntCategoryParams = TypedDict('ProducthuntCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

ProducthuntCategoryProductsResponse = ModelProducthuntCategoryProductsResponseDoc
ProducthuntCategoryProductsParams = TypedDict('ProducthuntCategoryProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'page_size': NotRequired[int],
    'featured_only': NotRequired[bool],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'tags': NotRequired[str],
}, total=False)

ProducthuntLeaderboardResponse = ModelProducthuntLeaderboardResponseDoc
ProducthuntLeaderboardParams = TypedDict('ProducthuntLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'scope': NotRequired[Literal['daily', 'weekly', 'monthly', 'yearly']],
    'date': NotRequired[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'day': NotRequired[int],
    'week': NotRequired[int],
    'featured': NotRequired[bool],
    'order': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntProductResponse = ModelProducthuntProductResponseDoc
ProducthuntProductParams = TypedDict('ProducthuntProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

ProducthuntAboutResponse = ModelProducthuntAboutResponseDoc
ProducthuntAboutParams = TypedDict('ProducthuntAboutParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

ProducthuntAlternativesResponse = ModelProducthuntAlternativesResponseDoc
ProducthuntAlternativesParams = TypedDict('ProducthuntAlternativesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'first': NotRequired[int],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
    'tags': NotRequired[str],
}, total=False)

ProducthuntCustomersResponse = ModelProducthuntCustomersResponseDoc
ProducthuntCustomersParams = TypedDict('ProducthuntCustomersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'order': NotRequired[Literal['customers', 'latest_launch']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ProducthuntLaunchesResponse = ModelProducthuntLaunchesResponseDoc
ProducthuntLaunchesParams = TypedDict('ProducthuntLaunchesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
}, total=False)

ProducthuntMakersResponse = ModelProducthuntMakersResponseDoc
ProducthuntMakersParams = TypedDict('ProducthuntMakersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntReviewsResponse = ModelProducthuntReviewsResponseDoc
ProducthuntReviewsParams = TypedDict('ProducthuntReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

ProducthuntSearchResponse = ModelProducthuntSearchResponseDoc
ProducthuntSearchParams = TypedDict('ProducthuntSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'type': NotRequired[Literal['product', 'user', 'launch']],
    'page': NotRequired[int],
    'featured': NotRequired[bool],
    'topics': NotRequired[str],
}, total=False)

class ProducthuntGroup:
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryDefaultParams]) -> ProducthuntCategoryResponse: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsTextResponseParams]) -> str: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsDefaultParams]) -> ProducthuntCategoryProductsResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardDefaultParams]) -> ProducthuntLeaderboardResponse: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductDefaultParams]) -> ProducthuntProductResponse: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutStreamParams]) -> BinaryIO: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutTextResponseParams]) -> str: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutDefaultParams]) -> ProducthuntAboutResponse: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesStreamParams]) -> BinaryIO: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesTextResponseParams]) -> str: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesDefaultParams]) -> ProducthuntAlternativesResponse: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersStreamParams]) -> BinaryIO: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersTextResponseParams]) -> str: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersDefaultParams]) -> ProducthuntCustomersResponse: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesStreamParams]) -> BinaryIO: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesTextResponseParams]) -> str: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesDefaultParams]) -> ProducthuntLaunchesResponse: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersStreamParams]) -> BinaryIO: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersTextResponseParams]) -> str: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersDefaultParams]) -> ProducthuntMakersResponse: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsDefaultParams]) -> ProducthuntReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchDefaultParams]) -> ProducthuntSearchResponse: ...

OperationId = Literal[
    'producthunt-category',
    'producthunt-category-products',
    'producthunt-leaderboard',
    'producthunt-product',
    'producthunt-about',
    'producthunt-alternatives',
    'producthunt-customers',
    'producthunt-launches',
    'producthunt-makers',
    'producthunt-reviews',
    'producthunt-search',
]

class CrawloraClient:
    producthunt: ProducthuntGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-category'],
        params: ProducthuntCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-category-products'],
        params: ProducthuntCategoryProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCategoryProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-leaderboard'],
        params: ProducthuntLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-product'],
        params: ProducthuntProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-about'],
        params: ProducthuntAboutParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntAboutResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-alternatives'],
        params: ProducthuntAlternativesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntAlternativesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-customers'],
        params: ProducthuntCustomersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCustomersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-launches'],
        params: ProducthuntLaunchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntLaunchesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-makers'],
        params: ProducthuntMakersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntMakersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-reviews'],
        params: ProducthuntReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['producthunt-search'],
        params: ProducthuntSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-category'],
        params: ProducthuntCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-category-products'],
        params: ProducthuntCategoryProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCategoryProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-leaderboard'],
        params: ProducthuntLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-product'],
        params: ProducthuntProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-about'],
        params: ProducthuntAboutParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntAboutResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-alternatives'],
        params: ProducthuntAlternativesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntAlternativesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-customers'],
        params: ProducthuntCustomersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntCustomersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-launches'],
        params: ProducthuntLaunchesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntLaunchesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-makers'],
        params: ProducthuntMakersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntMakersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-reviews'],
        params: ProducthuntReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['producthunt-search'],
        params: ProducthuntSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ProducthuntSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ProductHuntClient(CrawloraClient):
    def __enter__(self) -> ProductHuntClient: ...
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ProducthuntCategoryDefaultParams]) -> ProducthuntCategoryResponse: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsTextResponseParams]) -> str: ...
    @overload
    def category_products(self, **params: Unpack[ProducthuntCategoryProductsDefaultParams]) -> ProducthuntCategoryProductsResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[ProducthuntLeaderboardDefaultParams]) -> ProducthuntLeaderboardResponse: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ProducthuntProductDefaultParams]) -> ProducthuntProductResponse: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutStreamParams]) -> BinaryIO: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutTextResponseParams]) -> str: ...
    @overload
    def about(self, **params: Unpack[ProducthuntAboutDefaultParams]) -> ProducthuntAboutResponse: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesStreamParams]) -> BinaryIO: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesTextResponseParams]) -> str: ...
    @overload
    def alternatives(self, **params: Unpack[ProducthuntAlternativesDefaultParams]) -> ProducthuntAlternativesResponse: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersStreamParams]) -> BinaryIO: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersTextResponseParams]) -> str: ...
    @overload
    def customers(self, **params: Unpack[ProducthuntCustomersDefaultParams]) -> ProducthuntCustomersResponse: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesStreamParams]) -> BinaryIO: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesTextResponseParams]) -> str: ...
    @overload
    def launches(self, **params: Unpack[ProducthuntLaunchesDefaultParams]) -> ProducthuntLaunchesResponse: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersStreamParams]) -> BinaryIO: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersTextResponseParams]) -> str: ...
    @overload
    def makers(self, **params: Unpack[ProducthuntMakersDefaultParams]) -> ProducthuntMakersResponse: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[ProducthuntReviewsDefaultParams]) -> ProducthuntReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ProducthuntSearchDefaultParams]) -> ProducthuntSearchResponse: ...

class AsyncProductHuntClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncProductHuntClient: ...
    producthunt: _AsyncProducthuntGroup
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryDefaultParams]) -> ProducthuntCategoryResponse: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsTextResponseParams]) -> str: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsDefaultParams]) -> ProducthuntCategoryProductsResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardDefaultParams]) -> ProducthuntLeaderboardResponse: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductDefaultParams]) -> ProducthuntProductResponse: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutStreamParams]) -> BinaryIO: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutTextResponseParams]) -> str: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutDefaultParams]) -> ProducthuntAboutResponse: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesStreamParams]) -> BinaryIO: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesTextResponseParams]) -> str: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesDefaultParams]) -> ProducthuntAlternativesResponse: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersStreamParams]) -> BinaryIO: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersTextResponseParams]) -> str: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersDefaultParams]) -> ProducthuntCustomersResponse: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesStreamParams]) -> BinaryIO: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesTextResponseParams]) -> str: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesDefaultParams]) -> ProducthuntLaunchesResponse: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersStreamParams]) -> BinaryIO: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersTextResponseParams]) -> str: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersDefaultParams]) -> ProducthuntMakersResponse: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsDefaultParams]) -> ProducthuntReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchDefaultParams]) -> ProducthuntSearchResponse: ...

class _AsyncProducthuntGroup:
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ProducthuntCategoryDefaultParams]) -> ProducthuntCategoryResponse: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsTextResponseParams]) -> str: ...
    @overload
    async def category_products(self, **params: Unpack[ProducthuntCategoryProductsDefaultParams]) -> ProducthuntCategoryProductsResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[ProducthuntLeaderboardDefaultParams]) -> ProducthuntLeaderboardResponse: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ProducthuntProductDefaultParams]) -> ProducthuntProductResponse: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutStreamParams]) -> BinaryIO: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutTextResponseParams]) -> str: ...
    @overload
    async def about(self, **params: Unpack[ProducthuntAboutDefaultParams]) -> ProducthuntAboutResponse: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesStreamParams]) -> BinaryIO: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesTextResponseParams]) -> str: ...
    @overload
    async def alternatives(self, **params: Unpack[ProducthuntAlternativesDefaultParams]) -> ProducthuntAlternativesResponse: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersStreamParams]) -> BinaryIO: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersTextResponseParams]) -> str: ...
    @overload
    async def customers(self, **params: Unpack[ProducthuntCustomersDefaultParams]) -> ProducthuntCustomersResponse: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesStreamParams]) -> BinaryIO: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesTextResponseParams]) -> str: ...
    @overload
    async def launches(self, **params: Unpack[ProducthuntLaunchesDefaultParams]) -> ProducthuntLaunchesResponse: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersStreamParams]) -> BinaryIO: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersTextResponseParams]) -> str: ...
    @overload
    async def makers(self, **params: Unpack[ProducthuntMakersDefaultParams]) -> ProducthuntMakersResponse: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[ProducthuntReviewsDefaultParams]) -> ProducthuntReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ProducthuntSearchDefaultParams]) -> ProducthuntSearchResponse: ...

ProducthuntCategoryDefaultParams = TypedDict('ProducthuntCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

ProducthuntCategoryTextResponseParams = TypedDict('ProducthuntCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

ProducthuntCategoryStreamParams = TypedDict('ProducthuntCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

ProducthuntCategoryProductsDefaultParams = TypedDict('ProducthuntCategoryProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'page_size': NotRequired[int],
    'featured_only': NotRequired[bool],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'tags': NotRequired[str],
}, total=False)

ProducthuntCategoryProductsTextResponseParams = TypedDict('ProducthuntCategoryProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'page_size': NotRequired[int],
    'featured_only': NotRequired[bool],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'tags': NotRequired[str],
}, total=False)

ProducthuntCategoryProductsStreamParams = TypedDict('ProducthuntCategoryProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'cursor': NotRequired[str],
    'page_size': NotRequired[int],
    'featured_only': NotRequired[bool],
    'order': NotRequired[str],
    'page': NotRequired[int],
    'tags': NotRequired[str],
}, total=False)

ProducthuntLeaderboardDefaultParams = TypedDict('ProducthuntLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'scope': NotRequired[Literal['daily', 'weekly', 'monthly', 'yearly']],
    'date': NotRequired[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'day': NotRequired[int],
    'week': NotRequired[int],
    'featured': NotRequired[bool],
    'order': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntLeaderboardTextResponseParams = TypedDict('ProducthuntLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'scope': NotRequired[Literal['daily', 'weekly', 'monthly', 'yearly']],
    'date': NotRequired[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'day': NotRequired[int],
    'week': NotRequired[int],
    'featured': NotRequired[bool],
    'order': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntLeaderboardStreamParams = TypedDict('ProducthuntLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'scope': NotRequired[Literal['daily', 'weekly', 'monthly', 'yearly']],
    'date': NotRequired[str],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'day': NotRequired[int],
    'week': NotRequired[int],
    'featured': NotRequired[bool],
    'order': NotRequired[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntProductDefaultParams = TypedDict('ProducthuntProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ProducthuntProductTextResponseParams = TypedDict('ProducthuntProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ProducthuntProductStreamParams = TypedDict('ProducthuntProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

ProducthuntAboutDefaultParams = TypedDict('ProducthuntAboutDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ProducthuntAboutTextResponseParams = TypedDict('ProducthuntAboutTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ProducthuntAboutStreamParams = TypedDict('ProducthuntAboutStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

ProducthuntAlternativesDefaultParams = TypedDict('ProducthuntAlternativesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'first': NotRequired[int],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
    'tags': NotRequired[str],
}, total=False)

ProducthuntAlternativesTextResponseParams = TypedDict('ProducthuntAlternativesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'first': NotRequired[int],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
    'tags': NotRequired[str],
}, total=False)

ProducthuntAlternativesStreamParams = TypedDict('ProducthuntAlternativesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'first': NotRequired[int],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
    'tags': NotRequired[str],
}, total=False)

ProducthuntCustomersDefaultParams = TypedDict('ProducthuntCustomersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'order': NotRequired[Literal['customers', 'latest_launch']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ProducthuntCustomersTextResponseParams = TypedDict('ProducthuntCustomersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'order': NotRequired[Literal['customers', 'latest_launch']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ProducthuntCustomersStreamParams = TypedDict('ProducthuntCustomersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'order': NotRequired[Literal['customers', 'latest_launch']],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
}, total=False)

ProducthuntLaunchesDefaultParams = TypedDict('ProducthuntLaunchesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
}, total=False)

ProducthuntLaunchesTextResponseParams = TypedDict('ProducthuntLaunchesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
}, total=False)

ProducthuntLaunchesStreamParams = TypedDict('ProducthuntLaunchesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cursor': NotRequired[str],
    'order': NotRequired[str],
}, total=False)

ProducthuntMakersDefaultParams = TypedDict('ProducthuntMakersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntMakersTextResponseParams = TypedDict('ProducthuntMakersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntMakersStreamParams = TypedDict('ProducthuntMakersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'cursor': NotRequired[str],
}, total=False)

ProducthuntReviewsDefaultParams = TypedDict('ProducthuntReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ProducthuntReviewsTextResponseParams = TypedDict('ProducthuntReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ProducthuntReviewsStreamParams = TypedDict('ProducthuntReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

ProducthuntSearchDefaultParams = TypedDict('ProducthuntSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'type': NotRequired[Literal['product', 'user', 'launch']],
    'page': NotRequired[int],
    'featured': NotRequired[bool],
    'topics': NotRequired[str],
}, total=False)

ProducthuntSearchTextResponseParams = TypedDict('ProducthuntSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'type': NotRequired[Literal['product', 'user', 'launch']],
    'page': NotRequired[int],
    'featured': NotRequired[bool],
    'topics': NotRequired[str],
}, total=False)

ProducthuntSearchStreamParams = TypedDict('ProducthuntSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'type': NotRequired[Literal['product', 'user', 'launch']],
    'page': NotRequired[int],
    'featured': NotRequired[bool],
    'topics': NotRequired[str],
}, total=False)
