from cadquery import cq

cq = cq

# Step 1: Create a long and thin cylinder
result = (cq.Workplane("XY")
           .circle(0.02262 / 2).extrude(0.75)
           )

# Step 2: Create three circular holes within the cylinder
hole1 = (cq.Workplane("XY")
          .center(0, 0.004167).circle(0.015476 / 2).extrude(-0.75)
          )
hole2 = (cq.Workplane("XY")
          .center(0, 0.123228).circle(0.015476 / 2).extrude(-0.75)
          )
hole3 = (cq.Workplane("XY")
          .center(0, 0.06399).circle(0.015476 / 2).extrude(-0.75)
          )

# Step 3: Position the three circular holes within the cylinder
result = result.cut(hole1)
result = result.cut(hole2)
result = result.cut(hole3)

# Step 4: Combine the cylinder and holes into a single assembly and apply the necessary rotations and translations
result = (result
           .rotate((0, 0, 0), (0, 0, 1), 0)  # rotate around z-axis
           .translate((0, 0, 0))  # translate to origin
           )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")