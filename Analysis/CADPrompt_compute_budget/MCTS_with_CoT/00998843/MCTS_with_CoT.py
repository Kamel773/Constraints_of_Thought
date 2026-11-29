import cadquery as cq

base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_dia = 0.2
upper_center_y = -(base_width/2) + (upper_width/2)
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)
base_vol = base_length * base_width * base_height
upper_vol = upper_length * upper_width * upper_height
base_centroid_y = 0
upper_centroid_y = upper_center_y
total_vol = base_vol + upper_vol
com_y = (base_vol * base_centroid_y + upper_vol * upper_centroid_y) / total_vol
base_centroid_z = base_height / 2
upper_centroid_z = base_height + upper_height / 2
com_z = (base_vol * base_centroid_z + upper_vol * upper_centroid_z) / total_vol
result = result.translate((0, -com_y, -com_z))
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia, depth=base_height + upper_height)
)
result.val().exportStl("MCTS_with_CoT.stl")