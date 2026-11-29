import cadquery as cq

# Create the main rectangle as a wire (convert to face)
main_face = cq.Workplane('XY').rect(1.1056, 1.22951).close().consolidateWires().toPending().faces().val()

# Create left rectangle as a wire (convert to face and move)
left_face = cq.Workplane('XY')\
    .center(-1.1056/2, 0)\
    .rect(0.368852, 1.76342)\
    .close().consolidateWires().toPending().faces().val()

# Create right rectangle as a wire (convert to face and move)
right_face = cq.Workplane('XY')\
    .center(1.1056/2, 0)\
    .rect(0.368852, 1.76342)\
    .close().consolidateWires().toPending().faces().val()

# Combine all faces into one compound and make a Workplane
all_faces = [main_face, left_face, right_face]
combined = cq.Workplane('XY').add(all_faces[0]).add(all_faces[1]).add(all_faces[2])

# Union the faces and extrude
result = combined.union().consolidateWires().extrude(0.122951)

# Export the result as an STL file
result.val().exportStl("CTP.stl")