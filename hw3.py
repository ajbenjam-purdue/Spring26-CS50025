import sys

# Use this file to write your queries. Submit this file in Gradescope after finishing your homework.

#TODO: Write your username and answer to each query as a string in the return statements in the functions below.
# Do not change the function names.

#Your resulting tables should have the attributes in the same order as appeared in the sample answers.

# Make sure to test that python prints out the strings correctly.

# usage: python3 hw3.py


def username():
    return "ajbenjam"


def query1():
    return r"""
    SELECT n.name AS neighbourhood, AVG(p.price) AS avg_price, COUNT(p.id) AS place_count, MAX(p.price) AS max_price, MIN(p.price) AS min_price 
    FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    GROUP BY n.name;
    """


def query2():
    return r"""
    SELECT n.name AS neighbourhood, AVG(p.price) AS avg_price, COUNT(p.id) AS place_count, MAX(p.price) AS max_price, MIN(p.price) AS min_price
    FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    GROUP BY n.name
    HAVING COUNT(p.id) >= 4;
    """


def query3():
    return r"""
    SELECT n.name, r.room_type, AVG(p.price) AS avg_price, COUNT(p.id) AS room_count, MAX(p.price) AS max_price, MIN(p.price) AS min_price
    FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    JOIN room r ON p.room_type_id = r.room_type_id
    GROUP BY n.name, r.room_type;
    """


def query4():
    return r"""
    SELECT a.area, n.name AS neighbourhood, p.id, p.name, p.price FROM area a
    JOIN neighbourhood n ON a.area_id = n.area_id
    LEFT JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    WHERE a.area = 'Staten Island';
    """


def query5():
    return r"""
    SELECT a.area, n.name AS neighbourhood, COUNT(p.id) AS place_count, AVG(p.price) AS avg_price
    FROM area a
    LEFT JOIN neighbourhood n ON a.area_id = n.area_id
    LEFT JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    WHERE a.area NOT IN ('Manhattan', 'Brooklyn')
    GROUP BY a.area_id, n.neighbourhood_id;
    """


def query6():
    return r"""
    SELECT a.area, n.name AS neighbourhood, COUNT(p.id) AS place_count, AVG(p.price) AS avg_price
    FROM area a
    LEFT JOIN neighbourhood n ON a.area_id = n.area_id
    LEFT JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    WHERE a.area NOT IN ('Manhattan', 'Brooklyn')
    GROUP BY a.area_id, n.neighbourhood_id
    HAVING COUNT(p.id) >= 2;
    """


def query7():
    return r"""
    SELECT n.name FROM neighbourhood n
    JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    GROUP BY n.name HAVING COUNT(p.id) >= 5 AND MIN(p.price) <= 70;
    """


def query8():
    return r"""
    SELECT p.id, p.name, p.price, r.room_type FROM place p
    JOIN room r ON p.room_type_id = r.room_type_id
    WHERE p.price = (SELECT MIN(price) FROM place);
    """


def query9():
    return r"""
    SELECT h.host_id, h.host_name, COUNT(p.id) as count_places
    FROM host h
    JOIN place p ON h.host_id = p.host_id
    GROUP BY h.host_id ORDER BY count_places DESC LIMIT 1;
    """


def query10():
    return r"""
    SELECT 'neighbourhood with cheapest price' AS neghborhood, n.name, p.price
    FROM neighbourhood n
    JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    WHERE p.price = (SELECT MIN(price) FROM place)
    UNION
    SELECT 'neighbourhood with most expensive price' AS neghborhood, n.name, p.price
    FROM neighbourhood n
    JOIN place p ON n.neighbourhood_id = p.neighbourhood_id
    WHERE p.price = (SELECT MAX(price) FROM place);
    """


#Do not edit below
queries = [
    query1(),
    query2(),
    query3(),
    query4(),
    query5(),
    query6(),
    query7(),
    query8(),
    query9(),
    query10()
]
queries = [q.strip() for q in queries]

if __name__ == "__main__":
    for i, query in enumerate(queries):
        breaker = "=" * 24
        print(f"Your answer for query {i + 1} is:\n{breaker}\n{query}\n{breaker}")
