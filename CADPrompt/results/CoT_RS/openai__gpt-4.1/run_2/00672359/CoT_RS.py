import cadquery as cq

# Parameters
a = 0.32592  # side of square and triangle right-angle edges
extrude_height = 0.023387

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the square
wp = wp.polyline([
    (0, 0),
    (a, 0),
    (a, a),
    (0, a),
    (0, 0)
])

# Draw the right triangle on top of the square
# The triangle will be attached to the top edge of the square (from (0,a) to (a,a))
wp = wp.polyline([
    (0, a),            # start at left top of square
    (a, a),            # right top of square
    (a, a + a),        # vertical up by a from (a, a)
    (0, a),            # back to start to close
])

# Close the profile and extrude
result = wp.close().extrude(extrude_height)

# Export as STL
result.val().exportStl("CoT_RS.stl")