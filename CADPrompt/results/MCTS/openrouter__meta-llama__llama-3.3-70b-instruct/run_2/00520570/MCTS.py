from cadquery import cq

# Define the dimensions
base_width = 0.767871 # meters
top_width = 1.04978  # meters
height = 0.576632  # meters
length = 0.012814  # meters

# Sketch the isosceles trapezoid's base shape
trapezoid = (cq.Workplane("XY")
              .rect(base_width, length, centered=True)
              .workplane(offset=height)
              .rect(top_width, length, centered=True)
              .loft(combine=True))

# Extrude the sketched base shape to the specified height
trapezoid = trapezoid.faces("<Z"
                  ).fillet(0.01)

# Position and align the 3D trapezoid to ensure it is centered,
# then apply the necessary rotation and translation adjustments
# to achieve the proper orientation
trapezoid = (trapezoid
              .rotate((0, 0, 0), (0, 0, 1), 0)
              .translate((0, 0, 0)))

# Export the result to an STL file
trapezoid.val().exportStl("MCTS.stl")