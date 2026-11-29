import cadquery as cq

cyl_diameter = 0.651607
cyl_height = 0.325804
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006

result = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

block_z = cyl_height/2 + block_height/2 + 0.01
block_x = (cyl_diameter/2) + (block_length/2)

block = (
    cq.Workplane("XY")
    .center(block_x, 0)
    .workplane(offset=block_z)
    .box(block_length, block_width, block_height, centered=(True, True, True))
)
result = result.union(block)

hole_diameter = block_width * 0.7
hole_offset = (cyl_diameter/2) * 0.7

# Instead of orderByDistanceToPoint (which does not exist), select the face furthest in +Z.
top_face = result.faces("<Z").val()

# Create a workplane on the top face's center and make the hole
result = cq.Workplane(obj=result.val()).faces("<Z").workplane(centerOption="CenterOfMass").center(hole_offset, 0).hole(hole_diameter, cyl_height)

result.val().exportStl("MCTS_with_CoT.stl")