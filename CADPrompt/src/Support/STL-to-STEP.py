"""Convert dataset STL meshes to faceted STEP solids without changing units.

Requires cadquery (including OCP). Analytic surfaces are not reconstructed.
Each source-relative path is preserved. Existing STEP files are skipped unless
--overwrite is supplied. Conversion outcomes are saved in conversion_report.csv.
"""

import argparse
import csv
from pathlib import Path
import shutil

import cadquery as cq
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
from OCP.StlAPI import StlAPI_Reader
from OCP.TopoDS import TopoDS_Shape


def convert(source, destination, tolerance):
    raw = TopoDS_Shape()
    if not StlAPI_Reader().Read(raw, str(source)) or raw.IsNull():
        raise ValueError("Could not read STL geometry")
    sewing = BRepBuilderAPI_Sewing(tolerance)
    sewing.Add(raw)
    sewing.Perform()
    shape = cq.Shape.cast(sewing.SewedShape())
    shells = shape.Shells()
    if not shells:
        raise ValueError("Mesh did not produce any shells")
    solids = []
    for shell in shells:
        if not shell.Closed():
            raise ValueError("Mesh contains an open shell; cannot create a closed solid")
        solid = cq.Solid.makeSolid(shell).fix()
        if not solid.isValid() or solid.Volume() <= 0:
            raise ValueError("Mesh did not produce a valid positive-volume solid")
        solids.append(solid)
    result = cq.Compound.makeCompound(solids)
    if not result.isValid():
        raise ValueError("Converted compound is invalid")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(".tmp.step")
    try:
        cq.exporters.export(result, str(temporary), exportType="STEP")
        imported = cq.importers.importStep(str(temporary)).val()
        if not imported.isValid() or len(imported.Solids()) != len(solids):
            raise ValueError("STEP round-trip validation failed")
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)
    return len(solids)


def main():
    dataset = Path(__file__).resolve().parents[2] / "Dataset"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=dataset / "CADPrompts")
    parser.add_argument("--output", type=Path, default=dataset / "CADPrompts_STEP")
    parser.add_argument("--tolerance", type=float, default=1e-7,
                        help="Sewing tolerance in source coordinate units (default: 1e-7)")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if not args.source.is_dir():
        parser.error(f"Source directory does not exist: {args.source}")
    if args.tolerance <= 0:
        parser.error("Tolerance must be positive")
    source_root, output_root = args.source.resolve(), args.output.resolve()
    if source_root == output_root or source_root in output_root.parents or output_root in source_root.parents:
        parser.error("Source and output must be separate, non-nested directories")
    files = sorted(p for p in source_root.rglob("*") if p.is_file() and p.suffix.lower() == ".stl")
    output_root.mkdir(parents=True, exist_ok=True)
    rows = []
    for index, source in enumerate(files, 1):
        relative = source.relative_to(source_root)
        destination = (output_root / relative).with_suffix(".step")
        status, detail = "SKIPPED", "STEP already exists"
        try:
            if args.overwrite or not destination.exists():
                solids = convert(source, destination, args.tolerance)
                status, detail = "CONVERTED", f"{solids} solid(s); faceted geometry"
            prompt = source.parent / "Prompt_with_specific_measurements.txt"
            if prompt.exists():
                shutil.copy2(prompt, destination.parent / prompt.name)
        except Exception as error:
            status, detail = "FAILED", str(error)
        rows.append({"source": str(relative), "output": str(destination.relative_to(output_root)),
                     "status": status, "detail": detail})
        print(f"[{index}/{len(files)}] {status}: {relative} — {detail}", flush=True)
    report = output_root / "conversion_report.csv"
    with report.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["source", "output", "status", "detail"])
        writer.writeheader()
        writer.writerows(rows)
    for status in ("CONVERTED", "SKIPPED", "FAILED"):
        print(f"{status}: {sum(row['status'] == status for row in rows)}")
    print(f"Report: {report}")
    return int(any(row["status"] == "FAILED" for row in rows))


if __name__ == "__main__":
    raise SystemExit(main())
