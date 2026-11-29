import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_offset_from_left = 0.228625

base = cq.Workplane("XY").rect(length, width).extrude(height)

# Correct edge selector: use '|Z' for vertical edges at given X positions
xmax = length / 2 - 1e-6
xmin = -length / 2 + 1e-6
edges_to_fillet = base.edges("|Z and (>X %f or <X %f)" % (xmax, xmin))
solid = edges_to_fillet.fillet(fillet_radius)

hole_center_x = -length/2 + hole_offset_from_left
hole_center_y = width/2 - fillet_radius - hole_diameter/2 - 1e-4
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").center(hole_center_x, hole_center_y).hole(hole_diameter)

solid.val().exportStl("MCTS_with_CoT.stl")