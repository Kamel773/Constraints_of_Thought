import cadquery as cq
import math

# Parameters
o_center = (0, 0)
sector_angle = 40  # degrees, minor sector
outer_radius = 0.18
inner_offset = 0.005  # Small wall thickness
inner_radius = outer_radius - inner_offset

# Path rectangle params
rect_width = 0.0075
rect_height = 0.750037
rect_center = (-0.00375, 0)

# 1. Create sector profile (outer)
# The 'arc' method in cadquery.Sketch expects a different signature:
# arc(to, center)
outer_arc_end = (
    outer_radius * math.cos(math.radians(sector_angle)),
    outer_radius * math.sin(math.radians(sector_angle))
)
outer_arc_center = (0, 0)

outer_sector_sketch = (
    cq.Sketch()
    .segment((0, 0), (outer_radius, 0))
    .arc(
        outer_arc_end,
        outer_arc_center
    )
    .segment(outer_arc_end, (0, 0))
    .close()
)

# 2. Create path for sweep as a Wire, then use as 'path' argument in sweep
# CADQuery sweep expects the Workplane to have a pending wire profile to sweep;
# so we must use 'Workplane.sketch' to draw the profile, and 'Workplane.workplane' to define the path.
# The 'path' argument must be a Wire object.
rect_path_wire = (
    cq.Workplane('XY')
    .moveTo(rect_center[0], rect_center[1])
    .rect(rect_width, rect_height, centered=True)
    .close()
    .wire()
    .val()
)

# 3. Sweep outer sector along rectangle path (use 'path' argument explicitly)
outer_solid = (
    cq.Workplane("XZ")
    .placeSketch(outer_sector_sketch)
    .sweep(path=rect_path_wire)
)

# 4. Create inner (smaller) sector profile
inner_arc_end = (
    inner_radius * math.cos(math.radians(sector_angle)),
    inner_radius * math.sin(math.radians(sector_angle))
)
inner_arc_center = (0, 0)

inner_sector_sketch = (
    cq.Sketch()
    .segment((0, 0), (inner_radius, 0))
    .arc(
        inner_arc_end,
        inner_arc_center
    )
    .segment(inner_arc_end, (0, 0))
    .close()
)

# 5. Sweep inner sector along same path
inner_solid = (
    cq.Workplane("XZ")
    .placeSketch(inner_sector_sketch)
    .sweep(path=rect_path_wire)
)

# 6. Cut inner from outer to hollow out
hollow_sector = outer_solid.cut(inner_solid)

# 7. Transform (translate then rotate)
hollow_sector = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# 8. Export
hollow_sector.val().exportStl("CoT.stl")
