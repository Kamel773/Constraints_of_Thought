import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
second_diameter = 0.256849
second_height = 0.493151

# Create the first cylinder (base)
base_cyl = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Create the second cylinder, positioned so its base is centered on the base of the first cylinder
# It should start at the bottom of the first cylinder, not overlap
second_cyl = cq.Workplane('XY').circle(second_diameter / 2).extrude(second_height)
# Move the second cylinder so its base is at the bottom of the first cylinder (so minZ of both are aligned)
# The union will have the taller cylinder sticking out below the base cylinder

result = base_cyl.union(second_cyl.translate((0, 0, -second_height)))

result.val().exportStl("MCTS_with_Const.stl")
