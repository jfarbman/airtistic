from main import create_mountain_coordinates_index, MountainCoordinates


def test_create_mountain_coordinates_index_single_mountain():
    """Test creating index with a single mountain."""
    mountains = {
        "mountains": [
            {
                "name": "LongsPeak",
                "coordinates": {
                    "x": 23640,
                    "y": 29683
                }
            }
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert len(result) == 1
    assert isinstance(result[0], MountainCoordinates)
    assert result[0].name == "LongsPeak"
    assert result[0].x == 23640
    assert result[0].y == 29683


def test_create_mountain_coordinates_index_multiple_mountains():
    """Test creating index with multiple mountains."""
    mountains = {
        "mountains": [
            {
                "name": "LongsPeak",
                "coordinates": {
                    "x": 23640,
                    "y": 29683
                }
            },
            {
                "name": "TorreysPeak",
                "coordinates": {
                    "x": 21734,
                    "y": 22797
                }
            },
            {
                "name": "GraysPeak",
                "coordinates": {
                    "x": 21125,
                    "y": 22895
                }
            }
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert len(result) == 3
    assert all(isinstance(mountain, MountainCoordinates) for mountain in result)
    assert result[0].name == "LongsPeak"
    assert result[0].x == 23640
    assert result[0].y == 29683
    assert result[1].name == "TorreysPeak"
    assert result[1].x == 21734
    assert result[1].y == 22797
    assert result[2].name == "GraysPeak"
    assert result[2].x == 21125
    assert result[2].y == 22895


def test_create_mountain_coordinates_index_empty_list():
    """Test creating index with empty mountains list."""
    mountains = {
        "mountains": []
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert isinstance(result, list)
    assert len(result) == 0


def test_create_mountain_coordinates_index_zero_coordinates():
    """Test creating index with zero coordinates."""
    mountains = {
        "mountains": [
            {
                "name": "Origin",
                "coordinates": {
                    "x": 0,
                    "y": 0
                }
            }
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert len(result) == 1
    assert result[0].name == "Origin"
    assert result[0].x == 0
    assert result[0].y == 0


def test_create_mountain_coordinates_index_negative_coordinates():
    """Test creating index with negative coordinates."""
    mountains = {
        "mountains": [
            {
                "name": "NegativePeak",
                "coordinates": {
                    "x": -100,
                    "y": -200
                }
            }
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert len(result) == 1
    assert result[0].name == "NegativePeak"
    assert result[0].x == -100
    assert result[0].y == -200


def test_create_mountain_coordinates_index_preserves_order():
    """Test that the function preserves the order of mountains."""
    mountains = {
        "mountains": [
            {"name": "First", "coordinates": {"x": 1, "y": 1}},
            {"name": "Second", "coordinates": {"x": 2, "y": 2}},
            {"name": "Third", "coordinates": {"x": 3, "y": 3}}
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert result[0].name == "First"
    assert result[1].name == "Second"
    assert result[2].name == "Third"


def test_create_mountain_coordinates_index_returns_namedtuple():
    """Test that returned objects are MountainCoordinates namedtuples."""
    mountains = {
        "mountains": [
            {
                "name": "TestPeak",
                "coordinates": {
                    "x": 100,
                    "y": 200
                }
            }
        ]
    }
    
    result = create_mountain_coordinates_index(mountains)
    
    assert isinstance(result[0], MountainCoordinates)
    # Verify namedtuple attributes are accessible
    assert hasattr(result[0], 'x')
    assert hasattr(result[0], 'y')
    assert hasattr(result[0], 'name')
    # Verify namedtuple is indexable
    assert result[0][0] == 100  # x
    assert result[0][1] == 200  # y
    assert result[0][2] == "TestPeak"  # name
