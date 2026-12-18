from app import recommend, movies

for title in movies.title:
    results = recommend(title, 3)
    assert 0 < len(results) <= 3 and title not in results.title.values
    assert results.score.is_monotonic_decreasing
assert recommend("Batman Begins", 1).iloc[0].title.startswith("The Dark Knight")
