#target illustrator

/*
    Archimedean Spiral Generator for Adobe Illustrator 2026

    Dimensions are entered in millimetres and refer to the spiral path's
    centreline. The visible outside diameter is approximately:
        outer diameter + stroke width

    Generated as one editable, open Bézier path.
*/

(function () {
    var MM_TO_PT = 72 / 25.4;

    function numberFrom(field) {
        // Accept both decimal points and decimal commas.
        return parseFloat(String(field.text).replace(",", "."));
    }

    function addNumberField(parent, label, value, unit) {
        var row = parent.add("group");
        row.orientation = "row";
        row.alignChildren = ["left", "center"];

        var text = row.add("statictext", undefined, label);
        text.preferredSize.width = 175;

        var field = row.add("edittext", undefined, String(value));
        field.characters = 10;

        var unitText = row.add("statictext", undefined, unit || "");
        unitText.preferredSize.width = 70;
        return field;
    }

    try {
        if (app.documents.length === 0) {
            alert("Open or create an Illustrator document first.");
            return;
        }

        var doc = app.activeDocument;
        var layer = doc.activeLayer;

        if (layer.locked || !layer.visible) {
            alert("Select an unlocked, visible layer and run the script again.");
            return;
        }

        var dlg = new Window("dialog", "Archimedean Spiral – Diameter & Turns");
        dlg.orientation = "column";
        dlg.alignChildren = "fill";

        var dimensionsPanel = dlg.add("panel", undefined, "Spiral dimensions");
        dimensionsPanel.orientation = "column";
        dimensionsPanel.alignChildren = "left";
        dimensionsPanel.margins = 14;

        var innerField = addNumberField(dimensionsPanel, "Inner diameter", "3.3", "mm");
        var outerField = addNumberField(dimensionsPanel, "Outer diameter", "16.0", "mm");
        var turnsField = addNumberField(dimensionsPanel, "Turns", "6.75", "revolutions");
        var segmentsField = addNumberField(dimensionsPanel, "Segments per turn", "64", "segments");
        var strokeField = addNumberField(dimensionsPanel, "Stroke width", "0.15", "mm");

        var optionsPanel = dlg.add("panel", undefined, "Orientation");
        optionsPanel.orientation = "column";
        optionsPanel.alignChildren = "left";
        optionsPanel.margins = 14;

        var startAngleField = addNumberField(optionsPanel, "Start angle", "0", "degrees");

        var directionRow = optionsPanel.add("group");
        directionRow.add("statictext", undefined, "Direction").preferredSize.width = 175;
        var directionDropdown = directionRow.add("dropdownlist", undefined, ["Counter-clockwise", "Clockwise"]);
        directionDropdown.selection = 0;
        directionDropdown.preferredSize.width = 170;

        var growthRow = optionsPanel.add("group");
        growthRow.add("statictext", undefined, "Path order").preferredSize.width = 175;
        var growthDropdown = growthRow.add("dropdownlist", undefined, ["Inner to outer", "Outer to inner"]);
        growthDropdown.selection = 0;
        growthDropdown.preferredSize.width = 170;

        var note = dlg.add(
            "statictext",
            undefined,
            "Diameters are measured to the path centreline.\nThe spiral is placed around the active artboard centre.",
            {multiline: true}
        );
        note.alignment = "fill";

        var buttons = dlg.add("group");
        buttons.alignment = "right";
        buttons.add("button", undefined, "Cancel", {name: "cancel"});
        buttons.add("button", undefined, "Create", {name: "ok"});

        if (dlg.show() !== 1) {
            return;
        }

        var innerDiameterMm = numberFrom(innerField);
        var outerDiameterMm = numberFrom(outerField);
        var turns = numberFrom(turnsField);
        var segmentsPerTurn = numberFrom(segmentsField);
        var strokeWidthMm = numberFrom(strokeField);
        var startAngleDeg = numberFrom(startAngleField);

        if (!(innerDiameterMm >= 0)) {
            alert("Inner diameter must be zero or greater.");
            return;
        }
        if (!(outerDiameterMm > innerDiameterMm)) {
            alert("Outer diameter must be greater than inner diameter.");
            return;
        }
        if (!(turns > 0)) {
            alert("Turns must be greater than zero.");
            return;
        }
        if (!(segmentsPerTurn >= 4 && segmentsPerTurn <= 1000)) {
            alert("Segments per turn must be between 4 and 1000.");
            return;
        }
        if (!(strokeWidthMm > 0)) {
            alert("Stroke width must be greater than zero.");
            return;
        }
        if (isNaN(startAngleDeg)) {
            alert("Start angle must be a valid number.");
            return;
        }

        segmentsPerTurn = Math.round(segmentsPerTurn);

        var innerRadius = innerDiameterMm * MM_TO_PT / 2;
        var outerRadius = outerDiameterMm * MM_TO_PT / 2;
        var strokeWidth = strokeWidthMm * MM_TO_PT;
        var totalTheta = turns * 2 * Math.PI;
        var segmentCount = Math.max(1, Math.ceil(turns * segmentsPerTurn));
        var direction = directionDropdown.selection.index === 1 ? -1 : 1;
        var outward = growthDropdown.selection.index === 0;
        var startAngle = startAngleDeg * Math.PI / 180;

        var artboardIndex = doc.artboards.getActiveArtboardIndex();
        var rect = doc.artboards[artboardIndex].artboardRect;
        var centerX = (rect[0] + rect[2]) / 2;
        var centerY = (rect[1] + rect[3]) / 2;

        var points = [];
        var derivatives = [];
        var thetas = [];
        var radialSlope = (outerRadius - innerRadius) / totalTheta;

        var i;
        for (i = 0; i <= segmentCount; i++) {
            var theta = totalTheta * i / segmentCount;
            var radius;
            var drdTheta;

            if (outward) {
                radius = innerRadius + radialSlope * theta;
                drdTheta = radialSlope;
            } else {
                radius = outerRadius - radialSlope * theta;
                drdTheta = -radialSlope;
            }

            var angle = startAngle + direction * theta;
            var cosA = Math.cos(angle);
            var sinA = Math.sin(angle);

            points.push([
                centerX + radius * cosA,
                centerY + radius * sinA
            ]);

            // Derivative with respect to theta.
            derivatives.push([
                drdTheta * cosA - direction * radius * sinA,
                drdTheta * sinA + direction * radius * cosA
            ]);
            thetas.push(theta);
        }

        var path = layer.pathItems.add();
        path.name = "Archimedean Spiral " + turns + " turns, Ø" + innerDiameterMm + "–" + outerDiameterMm + " mm";
        path.closed = false;
        path.filled = false;
        path.stroked = true;
        path.strokeWidth = strokeWidth;
        path.setEntirePath(points);

        var pathPoints = path.pathPoints;
        for (i = 0; i < pathPoints.length; i++) {
            var p = points[i];
            var d = derivatives[i];
            var previousStep = i > 0 ? (thetas[i] - thetas[i - 1]) : 0;
            var nextStep = i < pathPoints.length - 1 ? (thetas[i + 1] - thetas[i]) : 0;

            pathPoints[i].anchor = p;
            pathPoints[i].leftDirection = [
                p[0] - d[0] * previousStep / 3,
                p[1] - d[1] * previousStep / 3
            ];
            pathPoints[i].rightDirection = [
                p[0] + d[0] * nextStep / 3,
                p[1] + d[1] * nextStep / 3
            ];
            pathPoints[i].pointType = PointType.SMOOTH;
        }

        doc.selection = null;
        path.selected = true;
        app.redraw();

        alert(
            "Spiral created successfully.\n\n" +
            "Turns: " + turns + "\n" +
            "Segments: " + segmentCount + "\n" +
            "Inner diameter: " + innerDiameterMm + " mm\n" +
            "Outer diameter: " + outerDiameterMm + " mm"
        );

    } catch (error) {
        alert(
            "Archimedean Spiral error:\n" +
            error.message +
            (error.line ? "\nLine: " + error.line : "")
        );
    }
})();
