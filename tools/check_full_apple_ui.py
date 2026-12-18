"""Fail the personal device build if a search-only or stock UI was selected."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1] / "clients/apple/App"
required = {
    "ParkApp.swift": ("private var discoveryHeader", "private func resumeCard", "DownloadArtwork(",
                      "home-manage-sites", "private var scopeMenus", "profileRow(icon:",
                      "if failed || catalogUnavailable", "VStack(spacing: 0) { section(index) }"),
    "SourceDirectory.swift": ("ParkSubpageHeader(", "ParkWorkCard(", "LazyVGrid("),
    "FavoriteShelf.swift": ("ParkSearchCapsule(",),
    "DownloadQueue.swift": ("ParkFlowLayout", "ParkGlassPillButtonStyle", "ParkCircleGlassButtonStyle"),
    "MovieReader.swift": ("class Reaper", "ShortMovieSurface"),
    "AggregateSearchPage.swift": ("ParkAdaptiveToolbar", "ParkResultPreview(", "ParkSiteBadge(",
                                  "identifierMenu", "resultGroups", ".siteConfirmation("),
    "ParkDesignSystem.swift": ("struct ParkGlassBackground", "struct ParkSubpageHeader",
                               "struct ParkSiteBadge", "struct ParkAdaptiveToolbar"),
}

missing = []
for filename, features in required.items():
    source = (root / filename).read_text(encoding="utf-8")
    for feature in features:
        if feature not in source:
            missing.append(f"{filename}: {feature}")
if missing:
    sys.exit("Full Apple UI is missing required components:\n" + "\n".join(missing))
print(f"Verified full UI source markers in {len(required)} files.")
