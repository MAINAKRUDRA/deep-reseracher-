"""Provider adapter factories; endpoints must be explicitly configured."""
from .http_json import HttpJsonAdapter

def configured_provider_adapters() -> tuple[HttpJsonAdapter, ...]:
    return (
        HttpJsonAdapter(name="web_search", base_url_env="WEB_SEARCH_API_URL",
            token_env="WEB_SEARCH_API_KEY", capabilities=("search", "research")),
        HttpJsonAdapter(name="apollo", base_url_env="APOLLO_API_URL",
            token_env="APOLLO_API_KEY", capabilities=("company_search", "people_search")),
        HttpJsonAdapter(name="linkedin", base_url_env="LINKEDIN_API_URL",
            token_env="LINKEDIN_API_TOKEN", capabilities=("company_search", "people_search")),
        HttpJsonAdapter(name="justdial", base_url_env="JUSTDIAL_API_URL",
            token_env="JUSTDIAL_API_TOKEN", capabilities=("company_search",)),
    )
