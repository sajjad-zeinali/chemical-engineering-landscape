// Iteration 50: shared public-interface language layer.
// One canonical mapping from recorded machine codes to the plain
// public labels shown to students. Codes themselves remain available
// in data attributes, expandable details, and downloads; they are
// never the primary visible text. No status is renamed for meaning,
// merged, upgraded, or hidden — distinctions are preserved.

export interface StatusInfo { label: string; cls: string; hint: string }

export const STATUS_LABELS: Record<string, StatusInfo> = {
  // Publication authorship (canonical vocabulary)
  AUTHORSHIP_VERIFIED: { label: 'Verified authorship', cls: 'complete', hint: 'Author names matched an external bibliographic record; not proof of full-text authorship.' },
  AUTHORSHIP_PARTIALLY_VERIFIED: { label: 'Partially verified authorship', cls: 'partial', hint: 'Only part of the author list could be matched; the list is incomplete or ambiguous.' },
  PLACEHOLDER_DOI_CONFIRMED: { label: 'Placeholder DOI confirmed', cls: 'partial', hint: 'The record is confirmed but has no DOI; no identifier was invented.' },
  AUTHORSHIP_AMBIGUOUS: { label: 'Ambiguous authorship', cls: 'partial', hint: 'Author identity could not be resolved with confidence.' },
  AUTHORSHIP_UNVERIFIABLE: { label: 'Authorship not verified', cls: 'unverified', hint: 'Author list could not be verified against an external record. This is not a judgement on the publication itself.' },
  PUBLICATION_IDENTITY_UNVERIFIED: { label: 'Publication identity not verified', cls: 'unverified', hint: 'The publication identity itself is not verified.' },
  // DOI status
  REAL_DOI: { label: 'Verified DOI', cls: 'complete', hint: 'A DOI is recorded for this source.' },
  DOI_NOT_AVAILABLE: { label: 'No DOI recorded', cls: 'partial', hint: 'No DOI is recorded for this record; any original placeholder is kept in the data and never displayed as an identifier.' },
  DOI_NOT_VERIFIED: { label: 'DOI not verified', cls: 'partial', hint: 'A DOI was recorded but external verification did not confirm it.' },
  // Faculty–publication / mapping attribution
  VERIFIED_ATTRIBUTION: { label: 'Verified attribution', cls: 'complete', hint: 'Supported by matching author names in the cited publication.' },
  ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS: { label: 'Qualified attribution', cls: 'qualified', hint: 'Attribution supported only with qualifications; do not treat as fully verified.' },
  UNVERIFIED_ATTRIBUTION: { label: 'Unverified attribution', cls: 'unverified', hint: 'This researcher–publication link is not confirmed and is excluded from active counts.' },
  INSUFFICIENT_EVIDENCE_TO_ASSESS: { label: 'Insufficient evidence to assess', cls: 'unverified', hint: 'No adequate evidence was available to assess this relationship.' },
  // Claim evidence status (audit overlay)
  VERIFIED_WITH_QUALIFICATIONS: { label: 'Verified with qualifications', cls: 'qualified', hint: 'Supported, but with stated qualifications; not presented as fully verified.' },
  PARTIALLY_SUPPORTED: { label: 'Partially supported', cls: 'partial', hint: 'Evidence is partial or weak; the claim is not fully verified.' },
  NOT_APPLICABLE: { label: 'Not applicable (gap record)', cls: 'gap', hint: 'This record documents missing evidence rather than a scientific finding.' },
  UNVERIFIABLE: { label: 'Unverifiable', cls: 'unverified', hint: 'Evidence could not be verified.' },
  UNSUPPORTED: { label: 'Unsupported', cls: 'unverified', hint: 'The available sources did not support this finding; it is retained with its status.' },
  CONTRADICTED: { label: 'Contradicted', cls: 'unverified', hint: 'A documented contradiction applies.' },
  // Trend classification
  SUPPORTED: { label: 'Supported', cls: 'complete', hint: 'Qualitative support in the collected sources.' },
  SUPPORTED_WITH_QUALIFICATIONS: { label: 'Supported with qualifications', cls: 'qualified', hint: 'Qualitative support with stated limitations.' },
  WEAKLY_SUPPORTED: { label: 'Weakly supported', cls: 'partial', hint: 'Limited qualitative support; no statistical strength is implied.' },
  // Research-question status
  OPEN: { label: 'Open', cls: 'partial', hint: 'Recorded in this collection with no documented answer yet. By itself this does not prove the problem is unsolved or a validated research gap — check the linked sources.' },
  PARTLY_ADDRESSED: { label: 'Partly addressed', cls: 'qualified', hint: 'This collection documents part of an answer; a complete resolution is not recorded in this collection. By itself this does not prove the remaining problem is unsolved or a validated research gap — check the linked sources.' },
  // Mapping confidence (recorded on the record; for researcher mappings the
  // displayed value may be capped by the builder's title-match derivation
  // rule — see Methodology #faculty-tiers. Confidence is always a separate
  // axis from evidence status, verification depth and tier.)
  High: { label: 'High confidence', cls: 'complete', hint: 'Recorded high confidence for this record. Confidence is separate from evidence status and verification depth — see Methodology.' },
  Medium: { label: 'Medium confidence', cls: 'medium', hint: 'Recorded medium confidence for this record; not equivalent to high confidence. See Methodology for what confidence does and does not mean.' },
  Low: { label: 'Low confidence', cls: 'low', hint: 'Recorded low confidence for this record: based on declared or limited evidence; not an established specialisation.' },
  // Documentation completeness (field pages)
  COMPLETE: { label: 'Documentation complete', cls: 'complete', hint: 'This field is fully documented in this collection. It does not mean the science is complete or more important.' },
  PARTIAL: { label: 'Documentation partial', cls: 'partial', hint: 'The scientific core is documented, but some parts are unavailable in this collection. It does not mean the field is less important.' },
};

/** Readable fallback for any code not in the map: same words, spaces
 *  instead of underscores, sentence case. Presentation only. */
export function humanizeCode(code: string): string {
  if (!code) return '';
  const words = code.replace(/_/g, ' ').trim().toLowerCase();
  return words ? words.charAt(0).toUpperCase() + words.slice(1) : code;
}

export function statusLabel(code: string): string {
  return STATUS_LABELS[code]?.label ?? humanizeCode(code);
}

// Iteration 86 canonical badge contract (shared by StatusBadge and the
// client Search/Explore/Compare/Evidence surfaces): a known code
// resolves to its mapped label/cls/hint above; an unknown or future
// code resolves to the humanised label with an empty class (plain
// badge, no colour claim — never a false 'complete') and no hint.
// Classification is the explicit per-code mapping above, never
// substring/regex guessing over code spellings.
export function statusInfoFor(code: string): StatusInfo {
  const info = STATUS_LABELS[code];
  if (info) return info;
  return { label: humanizeCode(code), cls: '', hint: '' };
}

// Claim type: how a statement was entered (plain form used in lists;
// the fuller gloss lives on the claim page itself).
const CLAIM_TYPE_LABELS: Record<string, string> = {
  VERIFIED_FACT: 'Factual statement (as recorded)',
  QUANTITATIVE_EXTRACTED: 'Value from a source (as recorded)',
  INTERPRETATION: 'Interpretation (as recorded)',
  UNCERTAIN: 'Uncertain statement (as recorded)',
  ASSUMPTION: 'Assumption (as recorded)',
  DERIVED: 'Derived statement (as recorded)',
};
export function claimTypeLabel(code: string): string {
  return CLAIM_TYPE_LABELS[code] ?? humanizeCode(code);
}

// Verification depth: short plain form for list contexts (the fuller
// "what was checked" sentence lives on claim pages / Methodology).
const DEPTH_LABELS: Record<string, string> = {
  REGISTRY_METADATA_ONLY: 'Bibliographic record checked only',
  METADATA_ONLY: 'Metadata checked only',
  BIBLIOGRAPHIC_ONLY: 'Bibliographic record checked only',
  PARTIAL_METADATA: 'Part of the metadata checked',
  PARTIAL_BIBLIOGRAPHIC: 'Partial bibliographic check',
  METADATA_AND_ABSTRACT: 'Metadata and abstract checked',
  REGISTRY_FULL_TEXT_STATUS: 'Full-text status recorded',
  FULL_TEXT_CONFIRMED: 'Full text confirmed in the audit record',
  PUBLISHER_PDF: 'Publisher PDF recorded',
  PUBLISHER_PAGE_CONFIRMED: 'Publisher page confirmed',
  REGISTRY_PLUS_PUBLISHER_SUMMARY: 'Registry data plus publisher summary',
  REGISTRY_PLUS_SOURCE_CONTEXT: 'Registry data plus source context',
  REGISTRY_PLUS_CROSS_FIELD_CHECK: 'Registry data plus cross-field check',
  REGISTRY_PLUS_DOMAIN_KNOWLEDGE: 'Registry data plus domain knowledge',
  GAP_RECORD: 'No source attached',
  ASSUMPTION_ONLY: 'Recorded as an assumption',
  ASSUMPTION_OR_INTERPRETATION_ONLY: 'Recorded as assumption or interpretation',
  INTERPRETATION_ONLY: 'Recorded as an interpretation',
  INTERNALLY_INCONSISTENT_RECORD: 'Record internally inconsistent',
  OFFICIAL_SOURCE: 'Official source recorded',
  SOURCE_TYPE_OFFICIAL: 'Official-type source recorded',
};
export function depthLabel(code: string): string {
  return DEPTH_LABELS[code] ?? humanizeCode(code);
}

// Faculty link evidence strength (recorded signal class, in words).
// Iteration 73 (FAC-C1): the recorded DIRECT_PRIMARY code denotes a primary
// link derived from a publication-title match in the recorded publication
// sample (with canonical source reference); the public label now states that
// derivation instead of implying direct verification of the research field.
// The code itself is retained unchanged in data attributes and downloads.
const EVIDENCE_STRENGTH_LABELS: Record<string, string> = {
  DIRECT_PRIMARY: 'Primary link from matched publication',
  CORROBORATED_SECONDARY: 'Corroborated secondary link',
  SINGLE_SECONDARY: 'Single secondary link',
  INFERRED: 'Inferred link',
  INSUFFICIENT: 'Insufficient evidence',
};
export function evidenceStrengthLabel(code: string): string {
  return EVIDENCE_STRENGTH_LABELS[code] ?? humanizeCode(code);
}

// Research-question status in words (value unchanged in data).
export function questionStatusLabel(code: string): string {
  if (code === 'PARTLY_ADDRESSED') return 'Partly addressed';
  if (code === 'OPEN') return 'Open';
  return humanizeCode(code);
}

// Researcher–field mapping tier (evidence strength of the link only).
const TIER_LABELS: Record<string, string> = {
  PRIMARY: 'Primary research connection',
  SECONDARY: 'Secondary research connection',
  OCCASIONAL: 'Occasional research connection',
};
export function tierLabel(code: string): string {
  return TIER_LABELS[code] ?? humanizeCode(code);
}

// Institutions: full names supplied by the Iteration 50 brief.
// Expanded at first use per page; the acronym alone is used after.
const INSTITUTION_NAMES: Record<string, string> = {
  UT: 'University of Tehran (UT)',
  SUT: 'Sharif University of Technology (SUT)',
  AUT: 'Amirkabir University of Technology (AUT)',
};
export function institutionLabel(code: string): string {
  return INSTITUTION_NAMES[code] ?? code;
}
