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
    SELECT n.name, AVG(p.price), COUNT(p.id), MAX(p.price), MIN(p.price) FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    GROUP BY n.name;
	"""


def query2():
    return r"""
    SELECT n.name, AVG(p.price), COUNT(p.id), MAX(p.price), MIN(p.price)
    FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    GROUP BY n.name
    HAVING COUNT(p.id) >= 4;
	"""


def query3():
    return r"""
    SELECT n.name, r.room_type, AVG(p.price), COUNT(p.id), MAX(p.price), MIN(p.price)
    FROM place p
    JOIN neighbourhood n ON p.neighbourhood_id = n.neighbourhood_id
    JOIN room r ON p.room_type_id = r.room_type_id
    GROUP BY n.name, r.room_type;
	"""


def query4():
    return r"""
    SELECT * FROM place;
	"""


def query5():
    return r"""
    SELECT * FROM place;
	"""


def query6():
    return r"""
    SELECT * FROM place;
	"""


def query7():
    return r"""
    SELECT * FROM place;
	"""


def query8():
    return r"""
    SELECT * FROM place;
	"""


def query9():
    return r"""
    SELECT * FROM place;
	"""


def query10():
    return r"""
    SELECT * FROM place;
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
