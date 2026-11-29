import cadquery as cq
# Create a sketch of the larger rectangle with dimensions 1.125 units by1.5units and extrude it to a height of0.06 units to form the base object
base_object = cq.Workplane("XY").rect(1.125, 1.5).extrude(0.06)
# Create a sketch of the smaller rectangle on the top face of the base object with dimensions 0.3825units by 0.7575 units and negatively extrude it to a depth of0.03 units to form the slot
def create_slot(base):
    return base.faces("+Z").workplane().rect(0.3825, 0.7575).cutBlind(0.03)
result = create_slot(base_object)
result.val().exportStl("MCTS_with_CoT.stl")