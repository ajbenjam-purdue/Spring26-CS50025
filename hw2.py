import sys

# Use this file to write your queries. Submit this file in Gradescope after finishing your homework.

#TODO: Write your username and answer to each query as a string in the return statements in the functions below.
# Do not change the function names.

#Your resulting tables should have the attributes in the same order as appeared in the sample answers.

# Make sure to test that python prints out the strings correctly.

# usage: python3 hw2.py


def username():
    return "ajbenjam"


def query1():
    return r"""
    SELECT p.id, p.name, h.host_name, r.room_type, p.price, n.name AS neighbourhood, a.area FROM place p
    JOIN host h ON p.host_id = h.host_id
    JOIN room r ON p.room_type_id = r.room_type_id
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    JOIN area a ON n.area_id = a.area_id
    WHERE n.name = 'Harlem';
"""


def query2():
    return r"""
    SELECT p.id, p.name, h.host_name, r.room_type, p.price, p.longitude, p.latitude FROM place p
    JOIN host h ON p.host_id = h.host_id
    JOIN room r ON p.room_type_id = r.room_type_id
    WHERE latitude BETWEEN 40.75 AND 40.77
    AND longitude BETWEEN -73.99 AND -73.97;
"""


def query3():
    return r"""
    SELECT DISTINCT minimum_nights FROM place ORDER BY minimum_nights;
"""


def query4():
    return r"""
    SELECT AVG(price) AS avg_price, COUNT(id) as place_count, MAX(price) as max_price, MIN(price) as min_price FROM place;
"""


def query5():
    return r"""
    SELECT AVG(price) AS avg_price, COUNT(id) AS place_count, MAX(price) AS max_price, MIN(price) AS min_price FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    WHERE n.name = 'Harlem';
"""


def query6():
    return r"""
    SELECT name FROM neighbourhood WHERE name LIKE 'B%'
    UNION
    SELECT area FROM area WHERE area LIKE 'B%';
"""


def query7():
    return r"""
    SELECT area FROM area WHERE area_id NOT IN (
        SELECT n.area_id FROM place p 
        JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
        JOIN room r ON p.room_type_id = r.room_type_id
        WHERE r.room_type = 'Entire home/apt'
    );
"""


def query8():
    return r"""
    SELECT p1.name, p1.price, p2.name, p2.price FROM place p1 JOIN place p2 
    WHERE p1.neighbourhood_id = p2.neighbourhood_id 
    AND p1.room_type_id = p2.room_type_id 
    AND p1.number_of_reviews = p2.number_of_reviews AND p1.price < p2.price;
"""


def query9(): # Hideous
    return r"""
    SELECT p1.id AS place1_id, p2.id AS place2_id, p3.id AS place3_id, p1.price, p1.room_type_id FROM place p1 JOIN place p2 JOIN place p3
    WHERE p1.price = p2.price AND p2.price = p3.price AND p1.price < 100
    AND p1.neighbourhood_id != p2.neighbourhood_id AND p2.neighbourhood_id != p3.neighbourhood_id AND p1.neighbourhood_id != p3.neighbourhood_id
    AND p1.room_type_id = p2.room_type_id AND p2.room_type_id = p3.room_type_id
    AND p1.id < p2.id AND p2.id < p3.id;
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
    query9()
]
queries = [q.strip() for q in queries]

if __name__ == "__main__":
    for i, query in enumerate(queries):
        breaker = "=" * 24
        print(f"Your answer for query {i + 1} is:\n{breaker}\n{query}\n{breaker}")