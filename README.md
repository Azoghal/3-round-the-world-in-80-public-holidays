# Round the world in 80 holidays

Hopefully a fun little investigation into how many consecutive public holidays you can chain together by travelling.

# Todo
- [ ] Tidy everything up
- [ ] get distances between capital 

# Extra questions:
- What if you can't repeat a country?
- Shortest route? With assumption of capital city
    - If you include all cities with international airports
        - If we only include flights advertised for those dates?
- What if you include regional holidays too?
- What if you can only travel across land borders?
    - Allowing for chaining multiple countries in the same day
- How many days of extra holiday would you need to take to achieve a full year off?


# Tidying todo
- to answer the question of what's the longest streak, we don't actually have to build the graph
- it is actually the longest consecutively non-empty interval in the source data
- although with the only crossing land border extension, that does change the graph and we can't make the same assumption that a path as long as that interval is possible.
- so we still do want to make that first graph... 