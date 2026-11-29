import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151

# Create the first cylinder (base)
base_cyl = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Create the second cylinder, positioned so its base is centered on the base of the first cylinder
second_cyl = (
    cq.Workplane('XY')
    .circle(second_diameter / 2)
    .extrude(second_height)
)

# Combine the cylinders: the second cylinder starts at the same Z as the bottom of the first cylinder
result = base_cyl.union(second_cyl)

result.val().exportStl("MCTS_with_Const.stl")