
from cadquery import cq

# Create a rectangular table top
table_top = cq.Workplane('XY').rect(1.20302, 0.55872).extrude(0.020134)

# Create four legs, each being a long extruded square
leg = cq.Workplane('XY').rect(0.060403, 0.060403).extrude(0.75)

# Position the legs at each corner of the table top
table = (table_top
         .faces('>Z').union(leg.translate((0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75)))
         .faces('>Z').union(leg.translate((0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75)))
         .faces('>Z').union(leg.translate((-0.5 * (1.20302 - 0.060403), 0.5 * (0.55872 - 0.060403), -0.75)))
         .faces('>Z').union(leg.translate((-0.5 * (1.20302 - 0.060403), -0.5 * (0.55872 - 0.060403), -0.75)))
        )

# Save the output with .val().exportStl("CoT_RS.stl")
table.val().exportStl("CoT_RS.stl")