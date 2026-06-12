import pytest


class TestGetAll:
    def test_returns_list_with_required_fields(self, get):
        resp = get()
        assert resp.status_code == 200
        data = resp.json()["data"]
        countries = data["objects"]
        assert len(countries) > 0
        assert data["meta"]["total"] > 200

        required_fields = {"names", "codes", "capitals", "region", "population", "flag"}
        for country in countries[:10]:
            assert required_fields.issubset(country.keys())


class TestGetByAlphaCode:
    @pytest.mark.parametrize("code,expected_name", [("US", "United States"), ("DE", "Germany")])
    def test_returns_correct_country(self, get, code, expected_name):
        resp = get(params={"q": expected_name})
        assert resp.status_code == 200
        objects = resp.json()["data"]["objects"]
        assert len(objects) >= 1
        match = next(c for c in objects if c["codes"]["alpha_2"] == code)
        assert match["names"]["common"] == expected_name

    def test_invalid_code_returns_empty(self, get):
        resp = get(params={"q": "Nonexistentcountryxyz", "exact": "true"})
        assert resp.status_code == 200
        assert resp.json()["data"]["objects"] == []


class TestGetByName:
    def test_search_returns_matching_result(self, get):
        resp = get(params={"q": "Germany"})
        assert resp.status_code == 200
        objects = resp.json()["data"]["objects"]
        assert len(objects) >= 1
        assert objects[0]["names"]["common"] == "Germany"

    def test_nonexistent_name_returns_empty(self, get):
        resp = get(params={"q": "Nonexistentcountryxyz"})
        assert resp.status_code == 200
        assert resp.json()["data"]["objects"] == []


class TestGetByRegion:
    @pytest.mark.parametrize("region", ["Europe", "Asia"])
    def test_all_results_belong_to_region(self, get, region):
        resp = get(params={"region": region})
        assert resp.status_code == 200
        objects = resp.json()["data"]["objects"]
        assert len(objects) > 0
        for country in objects:
            assert country["region"] == region


class TestFullTextSearch:
    def test_exact_match_returns_single_country(self, get):
        resp = get(params={"q": "New Zealand", "exact": "true"})
        assert resp.status_code == 200
        objects = resp.json()["data"]["objects"]
        assert len(objects) >= 1
        match = [c for c in objects if c["names"]["common"] == "New Zealand"]
        assert len(match) == 1

    def test_nonexistent_fulltext_returns_empty(self, get):
        resp = get(params={"q": "Atlantis", "exact": "true"})
        assert resp.status_code == 200
        assert resp.json()["data"]["objects"] == []
