import csv

import requests
from lxml import html


TMDB_BASE_URL = "https://www.themoviedb.org"
TMDB_TOP_MOVIE_URL = "https://www.themoviedb.org/movie/top-rated"
TMDB_TOP_MOVIE_URL_WITH_PAGE = "https://www.themoviedb.org/discover/movie/items"
MOVIE_LIST_PATH = "data/top_100_movies.csv"

def get_movie_info(detail_url: str) -> dict:
    response = requests.get(detail_url, timeout=60)
    doc = html.fromstring(response.text)
    name = doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")
    year = doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")
    date = doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='release']/text()")
    tags = doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='genres']/a/text()")
    length = doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='runtime']/text()")
    score = doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent")
    director = doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[1]/p[1]/a/text()")
    author = doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[2]/p[1]/a/text()")
    slogan = doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/h3[1]/text()")
    description = doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/div/p/text()")
    movie_info = {
        "name": name[0].strip() if name else '',
        "year": year[0].strip() if year else '',
        "date": date[0].strip() if date else '',
        "tags": ','.join(tags) if tags else '',
        "length": length[0].strip() if length else '',
        "score": score[0].strip() if score else '',
        "director": ','.join(director) if director else '',
        "author": ','.join(author) if author else '',
        "slogan": slogan[0].strip() if slogan else '',
        "description": description[0].strip() if description else '',
    }
    return movie_info

def save_movies(movie_list: list, file_path: str):
    with open(file_path, "w", encoding="utf-8") as f:
        writer = csv.DictWriter(f, ["name", "year", "date", "tags", "length", "score", "director", "author", "slogan", "description"])
        writer.writeheader()
        writer.writerows(movie_list)

def main():
    movie_list = []
    for page in range(1, 6):
        print(f"📜 开始爬取第 {page} 页...")
        if page == 1:
            response = requests.get(TMDB_TOP_MOVIE_URL, timeout=60)
        else:
            response = requests.post(
                TMDB_TOP_MOVIE_URL_WITH_PAGE,
                data=f"air_date.gte=&air_date.lte=&certification=&certification_country=CN&debug=&first_air_date.gte=&first_air_date.lte=&include_adult=false&include_softcore=false&latest_ceremony.gte=&latest_ceremony.lte=&page={page}&primary_release_date.gte=&primary_release_date.lte=&region=&release_date.gte=&release_date.lte=2026-10-09&show_me=everything&sort_by=vote_average.desc&vote_average.gte=0&vote_average.lte=10&vote_count.gte=300&watch_region=CN&with_genres=&with_keywords=&with_networks=&with_origin_country=&with_original_language=&with_watch_monetization_types=&with_watch_providers=&with_release_type=&with_runtime.gte=0&with_runtime.lte=400",
                timeout=60
            )
        doc = html.fromstring(response.text)
        movie_el_list = doc.xpath(f"//*[@id='page_{page}']/div/div/div")
        for movie_el in movie_el_list:
            urls = movie_el.xpath("./div/div/a/@href")
            if urls:
                movie_url = TMDB_BASE_URL + urls[0]
                movie_info = get_movie_info(movie_url)
                movie_list.append(movie_info)
                print(movie_url, "->", movie_info)
        print(f"✅️ 第 {page} 页爬取完毕")
    save_movies(movie_list, MOVIE_LIST_PATH)
    print(f"💾 数据已保存至: {MOVIE_LIST_PATH}")


if __name__ == '__main__':
    main()
