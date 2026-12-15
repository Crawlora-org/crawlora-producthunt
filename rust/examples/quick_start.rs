use crawlora_producthunt::{Client, ModelProducthuntSearchResponseDoc, ProducthuntSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .producthunt
        .search(ProducthuntSearchParams {
            query: Some("Notion".to_owned()),
            type_: Some("product".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelProducthuntSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
