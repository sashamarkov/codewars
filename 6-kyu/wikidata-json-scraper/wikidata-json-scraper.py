import requests
​
def wikidata_scraper(url):
    headers = {
        'User-Agent': 'MyWikidataScraper/1.0 (your-email@example.com)'
    }
​
    result = {
        'ID': 'Unknown',
        'LABEL': 'No Label',
        'DESCRIPTION': 'No Description'
    }
​
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
​
        entities = data.get('entities', {})
        if not entities:
            return result
​
        entity_id = next(iter(entities))
        entity = entities[entity_id]
​
        result['ID'] = entity.get('id', entity_id)
        result['LABEL'] = entity.get('labels', {}).get('en', {}).get('value', 'No Label')
        result['DESCRIPTION'] = entity.get('descriptions', {}).get('en', {}).get('value', 'No Description')
​
    except Exception:
        pass 
​
    return result