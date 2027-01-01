# Upstream DHIS2 issues

> **Learning path · step 8 of 8** — External DHIS2 / API issues only. Prev: [Architecture overview](https://github.com/winterop-com/dhis2w/blob/main/docs/architecture/overview.md). Workarounds reference this repo with `packages/dhis2w-*` paths; the issues themselves are written so a DHIS2 maintainer can paste the repro. Internal-design discussion belongs in `docs/architecture/`, not here.

DHIS2 behaviours that surprised this workspace while it was built and tested against live v41 / v42 / v43
stacks and the v44 preview, written to be reported upstream. Each issue carries a repro a DHIS2 maintainer
can paste, so the maintainer can decide whether to fix it, document it, or close it as working as intended.

Issues are organised into **groups** by shared root cause or DHIS2 component. Every issue sits in exactly
one group, and a group whose issue stands alone is a group of one. Issue numbers are global and never
change, so links to an issue stay stable; gaps in the sequence are issues that came out of the file once
fixed on every supported major. 2.44 is not a release yet, so an issue seen only on 2.44 can be a
deliberate change that the 2.44 release notes will announce.

The HL7 IG Publisher issues (#103, #107, #132) are not DHIS2; they live in the dhis2w-fhir pack's [`IG_PUBLISHER_ISSUES.md`](https://github.com/winterop-com/dhis2w-fhir/blob/main/IG_PUBLISHER_ISSUES.md).

## How to report

One group is one upstream report. Copy the group's **Summary** as the ticket description and its
**Versions affected** line under it, then add each member issue below: its heading as a sub-title, then
its Repro, Expected and Actual verbatim. Once filed, put the ticket link in the group's **Reported** line
and in the status table's Reported column.

## Status by group

Each count is the number of the group's issues present on that release (STILL, PARTIAL or INVERTED in
the issue's status lines; YES on a new issue's first line counts too). Issues not retested on a
release, or inconclusive there, are not counted. The 2.42.7 and 2.43.2 columns count each issue's own
status line for that release, from the 2026-10-27 retest or, for the issues it did not re-run on
2.43.2, from the 2026-10-06 run; no column borrows another release's verdict. The 2.41.10 and 2.44
columns are unchanged since their last runs, so an issue added after those runs is not counted there.

| Group | Issues | 2.41.10 | 2.42.7 | 2.43.2 | 2.44-SNAPSHOT `c48aedc` | Reported |
| --- | --- | --- | --- | --- | --- | --- |
| [OpenAPI document (v41 / v42 / v43 / v44)](#openapi-document-v41--v42--v43--v44) | [#13](#13-outlierdetectionalgorithm-oas-enum-reports-mod_z_score-but-dhis2-rejects-that-value-at-runtime), [#14](#14-oas-routeauth-is-a-oneof-with-no-discriminator--and-the-auth-scheme-schemas-are-missing-their-jackson-type-field), [#15](#15-oas-emits-jobconfigurationjobparameters-and-webmessageresponse-as-undiscriminated-oneofs), [#28](#28-openapi-relativeperiods-schema-exposes-45-boolean-fields-instead-of-an-enum), [#42](#42-get-apisystemsettings-returns-keyanalysisdisplayproperty-name-lowercase--generated-systemsettings-enum-rejects-it), [#49](#49-v43-datavaluefollowuprequestperiod-is-typed-as-an-object-but-the-wire-accepts-a-string), [#51](#51-apitokenexpire-is-optional-in-the-openapi-document-and-required-by-apischemas-so-the-two-introspection-surfaces-disagree-on-whether-a-non-expiring-pat-is-representable), [#52](#52-no-version-invariant-generated-oauth2-client-schema-v41-emits-only-the-array-typed-oauth2client-v42v43-only-the-comma-string-dhis2oauth2client), [#80](#80-apicompletedatasetregistrations-has-no-component-schema-in-the-openapi-document), [#94](#94-apiopenapiopenapijson-types-the-same-id-reference-under-two-different-component-names-on-243x), [#95](#95-categoryoptionaggregationtype-is-schema-typed-boolean-on-2431-while-every-sibling-says-constant), [#100](#100-the-openapi-document-routes-put-apitypeuidsharing-for-23-types-whose-schema-says-shareable-false-and-the-refusal-blames-data-sharing), [#122](#122-the-openapi-documents-infoversion-reads-242-on-a-2431-server), [#123](#123-the-v41-openapi-document-keeps-api-in-servers0url-and-spells-every-path-key-unprefixed-and-path-is-either-ignored-or-silently-empty), [#133](#133-one-image-builds-a-different-openapi-document-and-apischemas-on-each-boot-colliding-members-resolve-in-no-fixed-order), [#144](#144-get-apimetadatadependencies-is-documented-to-answer-metadataexportparams-the-request-parameter-bag-not-the-export-bundle-it-returns), [#148](#148-importconflictsconflicts-is-documented-as-a-boolean-while-the-wire-carries-the-list-of-conflicts), [#155](#155-v41-and-v42-type-datavaluefollowuprequestdataelement-as-a-data-set-uid), [#156](#156-the-openapi-document-types-about-ninety-responses-as-typeany-which-is-not-an-openapi-30-type), [#157](#157-the-openapi-document-keys-117-to-122-paths-with-a-operationname-fragment-which-no-client-can-call) | 13 | 15 | 18 | 14 | not yet |
| [Authentication: OAuth2, OIDC and tokens](#authentication-oauth2-oidc-and-tokens) | [#4](#4-dhis2-oauth2-authorization-server-requires-10-undocumented-dhisconf-keys-all-set-together-or-authorizetoken-silently-degrade), [#4b](#4b-oauth2token-on-a-misconfigured-stack-returns-dhis2s-generic-401-instead-of-the-spring-as-error-json), [#4c](#4c-the-oauth2-signing-key-rotates-on-every-startup-so-every-outstanding-access-token-dies-v41-mints-an-opaque-token-and-issues-no-refresh-token-at-all), [#4d](#4d-dhis2-conflates-oauth2-and-oidc-across-its-config-keys-docs-and-code-paths), [#4h](#4h-dhis2-refuses-its-own-oauth2-jwts-with-invalid-mapping-claim-whatever-the-resolved-users-openid-says), [#9](#9-dhis2s-strict-oidc-property-parser-rejects-entire-provider-config-on-typos), [#39](#39-v41-oauth2-client-wire-shape--cid-not-clientid--strict-array-typed-multi-valued-fields), [#96](#96-on-2431-the-oauth2-authorization-server-500s-for-any-registered-client-whose-settings-or-grant-types-are-empty-and-post-apioauth2clients-creates-exactly-that-client), [#117](#117-the-multi-valued-oauth2-client-fields-take-arrays-on-v41-and-comma-separated-strings-on-v42v43-and-each-major-fails-silently-or-loudly-on-the-other-shape), [#120](#120-serverbaseurl-is-logged-as-invalid-for-a-value-that-satisfies-the-messages-own-rule-and-the-authorization-server-then-stamps-a-slashed-iss), [#134](#134-2427-2432-and-244-refuse-all-as-an-oauth2-client-scope-require-pkce-on-every-registered-client-and-report-the-scope-refusal-as-a-missing-required-property), [#154](#154-post-apiapitoken-drops-a-supplied-id-and-name-without-a-word) | 6 | 11 | 10 | 7 | not yet |
| [Server configuration (dhis.conf) and audit](#server-configuration-dhisconf-and-audit) | [#3](#3-blank-auditmetadata--audittracker--auditaggregate-in-dhisconf-silently-fall-back-to-audit-enabled-defaults), [#53](#53-the-audit-posture-lives-only-in-dhisconf-and-is-exposed-by-no-api-endpoint-so-it-cannot-be-verified-remotely), [#54](#54-dhis2-applies-create-update-delete-security-as-the-default-matrix-when-a-scope-key-is-absent-or-empty), [#137](#137-get-apiauditstrackedentity-answers-500-with-a-raw-nullpointerexception-message-when-trackedentities-is-absent-and-ignores-page--pagesize--paging-when-it-is-present), [#159](#159-2432-cannot-boot-with-the-aggregate-changelog-on-once-a-database-has-run-with-it-off-the-startup-toggle-names-a-trigger-function-a-2432-migration-dropped) | 3 | 4 | 5 | 2 | not yet |
| [Security headers and CORS](#security-headers-and-cors) | [#55](#55-dhis2-calls-spring-securitys-defaultsdisabled-and-never-emits-coop--coep--corp-so-cross-origin-isolation-headers-are-absent-on-every-stock-instance), [#60](#60-hsts-presence-depends-on-the-proxy-in-front-of-dhis2-and-csp-state-is-observable-only-on-the-wire--where-the-header-itself-is-instance-dependent), [#61](#61-keycorswhitelist-was-removed-from-systemsettings-the-cors-origin-list-is-only-readable-from-apiconfigurationcorswhitelist) | 3 | 3 | 3 | 3 | not yet |
| [Users, organisation unit scopes and authorities](#users-organisation-unit-scopes-and-authorities) | [#5](#5-organisationunits-post-inside-a-users-capture-scope-enforces-descendant-not-sibling-of-scope), [#26](#26-admin-ou-scope-is-cached-per-session--scope-changes-need-a-re-login), [#45](#45-v41-get-apiauthorities-returns-500), [#56](#56-v41-serves-passwordlastupdated-twice--flat-and-nested-under-usercredentials-v42v43-serve-only-the-flat-field), [#58](#58-v42v43-apiusers-exposes-no-2fa-state-for-other-users-admin-2fa-audit-moved-to-apiuserstwofactor-master-only), [#146](#146-v42-a-data-value-set-export-outside-the-accounts-data-scope-answers-200-with-an-empty-body) | 4 | 4 | 2 | 2 | not yet |
| [Metadata API and import](#metadata-api-and-import) | [#22c](#22c-apimetadata-bundle-import-drops-programruleactionprogramrule-link), [#23](#23-single-pass-apimetadata-with-datasets--dependencies-trips-a-hibernate-flush-error), [#24](#24-fresh-installs-built-in-tet-person--teas-first-namelast-name-collide-with-imports-sharing-those-names), [#27](#27-fresh-dhis2-installs-are-flaky-during-first-metadata-import), [#92](#92-apimetadata-import-rewrites-optionsortorder-to-a-0-based-sequence), [#104](#104-post-apimetadataimportstrategydelete-sorts-a-bundle-in-creation-order-so-a-type-and-the-attribute-it-collects-cannot-be-removed-in-one-post), [#119](#119-a-multi-type-post-apimetadataimportstrategydelete-answers-500-transaction-silently-rolled-back-naming-no-object), [#124](#124-preheatidentifiercode-does-not-resolve-code-keyed-references-and-names-a-uid-that-appears-nowhere-in-the-payload), [#149](#149-post-apimetadatadryruntrue-commits-the-bundle-dryrun-is-not-a-metadata-import-parameter-and-the-importer-accepts-it-without-a-word), [#150](#150-atomicmode-on-apimetadata-takes-only-all-and-none-and-silently-treats-object-or-any-unknown-value-as-all) | 5 | 9 | 6 | 6 | not yet |
| [Metadata reads: filters, field selection and ordering](#metadata-reads-filters-field-selection-and-ordering) | [#21](#21-attribute-value-filters-path-property-is-the-attribute-uid-not-attributevaluesvalue), [#29](#29-apimetadatafilterrootjunctionor-silently-ignores-rootjunction-and-ands-multiple-filters), [#47](#47-metadata-get-with-a-malformed-uid-returns-http-405-instead-of-404), [#48](#48-filtering-on-a-nested-geometry-path-geometrytype-returns-400-unknown-path-property), [#63](#63-datasetdatasetelements-is-serialised-in-a-different-order-on-every-request), [#93](#93-programrules-is-not-a-field-on-the-program-schema-and-fields-drops-it-without-a-word), [#128](#128-filterperiodtypeopvalue-on-apidatasets-answers-400-e1003-for-every-operator-and-spelling-so-the-period-type-cannot-be-filtered-server-side) | 5 | 7 | 7 | 7 | not yet |
| [Metadata write validation: names, codes and references](#metadata-write-validation-names-codes-and-references) | [#4g](#4g-dhis2-accepts-whitespace-abusive-values-for-name-shortname-and-code-on-metadata-create), [#34](#34-v43-categorycombocategorys-legacy-alias-dropped--wire-writes-silently-no-op-without-categories), [#65](#65-optioncode-is-required-while-its-sibling-categoryoptioncode-is-optional-and--counts-as-missing), [#66](#66-an-empty-string-code-is-silently-stored-as-absent-rather-than-kept-or-rejected), [#110](#110-a-program-stage-can-exist-with-program-null), [#111](#111-metadata-name-fields-store-comparison-characters-literally-and-serve-them-unescaped) | 5 | 6 | 6 | 6 | not yet |
| [Translations](#translations) | [#82](#82-post-apitypeuidtranslations-is-refused-with-e1004-only-identifiable-object-collections-can-be-removed-from), [#83](#83-an-objects-translations-come-back-in-a-content-derived-order-that-discards-the-order-they-were-written-in) | 2 | 2 | 2 | 2 | not yet |
| [Sharing](#sharing) | [#38](#38-sharingobjectexternalaccess-dropped-from-the-wire-schema-writes-that-carry-it-answer-200-and-discard-it), [#59](#59-no-reliable-server-side-filter-for-non-default-sharing-publicaccessexternalaccess-are-unfilterable-sharingpublic-is-an-ineffective-volume-reducer), [#101](#101-get-apisharing-reports-no-metaallowexternalaccess-so-no-caller-can-discover-whether-a-type-permits-external-access-at-all) | 3 | 3 | 3 | 3 | not yet |
| [Maps](#maps) | [#114](#114-v41-24191-a-map-layer-cannot-be-saved-with-its-references-through-the-api), [#138](#138-a-map-layers-fixed-periods-cannot-be-written-through-apimetadata-periods-fails-on-a-transient-period-and-rawperiods-is-dropped), [#165](#165-importing-a-map-layer-with-the-axes-a-read-gives-clears-its-data-items-and-organisation-units) | 1 | 2 | 3 | 2 | not yet |
| [Aggregate data values and /api/dataValueSets import counts](#aggregate-data-values-and-apidatavaluesets-import-counts) | [#2](#2-importstrategydelete-on-apidatavaluesets-is-a-soft-delete-that-still-blocks-parent-metadata-deletion), [#6](#6-bulk-apidatavaluesets-push-returns-409-even-when-every-rows-ignored-hiding-the-per-row-conflict-detail), [#50](#50-post--delete-apidatavalues-has-no-attributeoptioncombo-query-param--the-attribute-option-combo-is-addressed-by-cc--cp), [#84](#84-importstrategycreate-on-apidatavaluesets-overwrites-a-live-value-instead-of-conflicting), [#85](#85-apidatavaluesets-importcount-never-reports-imported-so-a-create-is-indistinguishable-from-a-correction), [#86](#86-blank-values-mean-opposite-things-on-the-two-data-surfaces-erasure-on-apitracker-e8120-on-apidatavaluesets), [#87](#87-importstrategydelete-of-a-data-value-that-was-never-written-materialises-a-tombstone-carrying-the-payloads-value), [#88](#88-inline-deleted-true-on-a-data-value-soft-deletes-it-but-is-counted-as-updated-never-deleted), [#112](#112-atomicmode-on-post-apidatavaluesets-has-no-effect-a-partly-invalid-import-commits-the-valid-rows-under-all-and-object-alike), [#129](#129-post-apidatavaluesetsdryruntrue-answers-500-dataentrygroupvalues-because-valid-is-null-for-five-of-one-data-sets-nineteen-data-elements), [#130](#130-post-apidatavaluesdryruntrue-accepts-dryrun-and-writes-the-value-anyway), [#140](#140-a-data-value-whose-data-set-has-been-deleted-cannot-be-deleted-through-the-api), [#161](#161-2427-answers-a-read-of-a-data-value-that-does-not-exist-with-409-and-no-error-code), [#162](#162-an-identical-post-apidatavaluesets-counts-as-updated-and-rewrites-storedby-on-243-where-241-and-242-ignore-it), [#163](#163-writing-a-data-value-needs-sharing-on-the-data-element-on-241-and-242-and-not-on-243-or-244) | 6 | 7 | 14 | 12 | not yet |
| [Aggregate data entry rules: periods, category option combos and data sets](#aggregate-data-entry-rules-periods-category-option-combos-and-data-sets) | [#35](#35-v43-post-apidatavaluesets-aborts-the-whole-chunk-when-a-de-belongs-to-multiple-datasets), [#41](#41-v43-e8023--e8024-strict-cocaoc-matching-on-post-apidatavaluesets--forcetrue-doesnt-bypass), [#76](#76-v43-aggregate-conflicts-no-longer-name-the-offending-object-e8122-drops-object-and-property), [#125](#125-a-top-level-dataset-key-on-a-apidatavaluesets-payload-makes-every-later-import-answer-409-e7644-with-the-period-rendered-as-null-and-a-freshly-created-data-set-is-invisible-to-the-open-periods-check-for-about-two-minutes), [#139](#139-a-superuser-is-exempt-from-the-open-future-periods-check-on-apidatavaluesets), [#164](#164-e8032-untimely-data-entry-names-neither-the-category-option-that-closed-nor-the-window-it-closed-on-and-a-window-ending-inside-a-period-closes-the-whole-period) | 1 | 2 | 5 | 5 | not yet |
| [Data set completeness registration](#data-set-completeness-registration) | [#78](#78-dryruntrue-on-apidatavaluesets-still-persists-the-completeness-registration), [#79](#79-completeness-registers-off-completedate-even-when-every-data-value-is-refused), [#81](#81-first-completeness-registration-for-a-never-persisted-period-fails-with-an-opaque-failed-to-flush-batchhandler-the-identical-retry-succeeds) | 2 | 2 | 1 | 1 | not yet |
| [Analytics](#analytics) | [#1](#1-apianalyticsrawdata-and-apianalyticsdatavalueset-require-the-json-url-suffix), [#36](#36-v43-building-event-analytics-for-an-event-program-with-2024-data-fails-with-column-yearly-does-not-exist) | 1 | 1 | 2 | 2 | not yet |
| [Predictors and expressions](#predictors-and-expressions) | [#31](#31-apiexpressionsdescription-parses-no-aggregator-spelling-in-predictor_generator-context-while-the-predictor-engine-runs-the-expressions-it-refuses), [#141](#141-post-apipredictorsuidrun-with-a-uid-that-does-not-exist-answers-500-with-a-nullpointerexception-message), [#142](#142-predictors-whose-generator-reads-data-produce-no-predictions), [#151](#151-post-apipredictorsrunpredictoruid-ignores-the-filter-and-runs-every-predictor) | 1 | 3 | 3 | 3 | not yet |
| [Tracker read parameters and organisation unit scope](#tracker-read-parameters-and-organisation-unit-scope) | [#67](#67-get-apitrackereventsprogramstageuid-demands-program-even-though-the-stage-pins-it), [#69](#69-get-apitrackereventsprogramxorgunity-filters-by-the-enrollment-owners-org-unit-not-the-events-own-orgunit), [#91](#91-get-apitrackerevents-demands-program-unconditionally-on-v43-and-the-singular-enrollment-filter-is-silently-ignored-on-every-major), [#98](#98-get-apitrackertrackedentities-silently-ignores-every-unrecognised-query-parameter-so-the-singular-trackedentity-turns-a-uid-scoped-read-into-an-unscoped-page), [#99](#99-put-apitrackerownershiptransfer-binds-a-different-organisation-unit-parameter-on-each-major-and-the-unbound-spelling-draws-a-tomcat-html-page), [#102](#102-apitrackerenrollments-and-apitrackerevents-accept-no-scope-but-program-and-the-second-refuses-in-html-while-the-first-refuses-in-json), [#113](#113-the-tracker-reads-take-the-organisation-units-as-orgunits-on-apitrackertrackedentities-and-apitrackerenrollments-but-orgunit-on-apitrackerevents-drop-or-refuse-the-other-spelling-and-only-read-the-mode-from-orgunitmode), [#121](#121-put-apitrackerownershiptransfer-answers-200-ownership-transferred-on-v41-and-2427-for-an-organisation-unit-that-does-not-exist-and-on-v41-for-an-invented-tracked-entity-or-program) | 5 | 5 | 7 | 7 | not yet |
| [Tracker reads: deleted rows, search and ordering](#tracker-reads-deleted-rows-search-and-ordering) | [#72](#72-entity-scoped-get-with-a-program-the-entity-is-not-enrolled-in-answers-404-trackedentity-could-not-be-found), [#74](#74-unique-tracked-entity-attributes-are-not-searched-instance-wide-by-apitrackertrackedentities), [#77](#77-a-tracked-entity-is-filterable-by-a-unique-program-attribute-it-does-not-carry-in-attributes), [#89](#89-includedeletedtrue-is-honoured-by-the-tracker-collection-endpoints-and-ignored-by-the-item-endpoints), [#90](#90-attribute-filtered-tracked-entity-search-drops-soft-deleted-entities-even-with-includedeletedtrue-while-uid-addressed-listing-returns-them), [#97](#97-get-apitrackertrackedentities-answers-409-e7145-column-reference-uid-is-ambiguous-when-ordered-by-trackedentity), [#105](#105-a-soft-deleted-tracked-entity-blocks-deletion-of-its-tracked-entity-type-and-no-tracker-query-will-show-the-row-that-is-blocking-it), [#106](#106-get-apitrackertrackedentitiestrackedentitytype-answers-an-empty-page-for-a-type-no-accessible-program-tracks-however-many-entities-of-it-the-instance-holds), [#108](#108-nested-enrollmentsevents-come-back-in-an-order-that-is-neither-the-events-date-nor-its-creation-and-order-is-accepted-and-ignored), [#109](#109-filtertrackedentityattributeeqvalue-on-apitrackertrackedentities-matches-without-regard-to-case-so-eq-is-not-equality), [#115](#115-get-apitrackerenrollments-ordered-by-createdat-or-updatedat-answers-409-column-reference-created-is-ambiguous-on-2419x-and-2426), [#116](#116-2426-and-2427-get-apitrackertrackedentitiestrackedentitytypeincludedeletedtrue-fails-inside-dhis2s-sql-trailing-junk-after-numeric-literal) | 9 | 11 | 10 | 9 | not yet |
| [Tracker import validation and timestamps](#tracker-import-validation-and-timestamps) | [#40](#40-v43-e1055-enrollment-error-message-says-categorycombo-but-actually-fires-on-enrollmentcategorycombo), [#62](#62-tracker-occurredat-and-datetime-data-values-are-zone-less-local-timestamps-under-fields-typed-instant), [#68](#68-a-tracker-event-naming-a-non-existent-enrollment-is-reported-as-e1079-different-program-not-as-a-missing-enrollment), [#70](#70-events-import-into-a-completed-enrollment-with-no-error-or-warning), [#71](#71-an-events-trackedentity-is-silently-ignored-when-it-contradicts-the-enrollments-owner), [#73](#73-create_and_update-enrolling-an-existing-tracked-entity-silently-rewrites-the-entitys-owning-org-unit), [#75](#75-e1302-puts-the-value-type---or-nothing-at-all---where-the-data-element-identifier-belongs), [#131](#131-a-program-rule-assigns--infinity-to-a-number-data-element-and-dhis2-then-refuses-its-own-assignment-with-e1302), [#152](#152-tracker-import-error-args-carry-java-tostring-dumps-including-an-internal-database-id-instead-of-identifiers), [#153](#153-a-tracked-entity-payload-whose-enrollment-carries-attributes-and-nested-events-is-refused-e1019-for-an-attribute-the-program-collects) | 6 | 8 | 10 | 8 | not yet |
| [Message conversations](#message-conversations) | [#17](#17-post-apimessageconversations-returns-the-new-uid-on-the-location-header-not-in-the-json-envelope), [#18](#18-post-apimessageconversationsuid-takes-textplain-body-send-requires-id-refs-for-attachments), [#18a](#18a-reply-endpoint-stores-the-request-body-verbatim-as-message-text), [#18b](#18b-attachments-on-send-needs-id-refs-not-bare-uid-strings), [#118](#118-delete-apimessageconversationsuid-answers-200-and-leaves-the-conversation-in-place) | 5 | 5 | 5 | 5 | not yet |
| [File resources and documents](#file-resources-and-documents) | [#16](#16-post-apidocuments-rejects-multipart-uploads-with-415-forcing-a-two-step-upload-flow), [#127](#127-file-resources-cannot-be-deleted-through-the-api-so-an-orphaned-document-resource-is-permanent) | 2 | 2 | 2 | 2 | not yet |
| [Validation results](#validation-results) | [#19](#19-get-apivalidationresults-silently-ignores-fields-and-fieldsall), [#145](#145-a-validation-results-period-is-served-without-its-identifier-and-a-nested-period-selection-comes-back-empty) | 0 | 1 | 2 | 2 | not yet |
| [Apps and App Hub](#apps-and-app-hub) | [#30](#30-apiapphub-returns-versionscreated-as-an-epoch-millis-integer-and-last_updated-as-null), [#46](#46-post-apiapphubversionid-returns-an-opaque-proxied-app-hub-404-when-given-an-app-id-instead-of-a-version-id) | 2 | 2 | 2 | 2 | not yet |
| [Login page and branding](#login-page-and-branding) | [#10](#10-login-page-system-setting-keys-are-a-mix-of-prefixed-and-unprefixed), [#11](#11-post-apistaticcontentlogo_front-succeeds-but-dhis2-keeps-serving-the-built-in-default-until-keyusecustomlogofronttrue-is-also-set), [#12](#12-dhis2-login-app-leaves-html-transparent-so-browser-zoom--100-exposes-the-browsers-background-below-the-page) | 2 | 3 | 3 | 3 | not yet |
| [Route API](#route-api) | [#4e](#4e-dhis2-route-api-api-token-auth-sends-authorization-apitoken-value--not-the-standard-bearer-scheme), [#57](#57-the-dhis2-public-route-authority-is-f_route_public_add-not-f_public_route_add), [#158](#158-a-route-forwards-the-callers-dhis2-username-x-forwarded-user-and-user-agent-to-the-third-party-target) | 1 | 3 | 3 | 2 | not yet |
| [Web API response envelope and list paging](#web-api-response-envelope-and-list-paging) | [#4f](#4f-dhis2s-webmessageresponse-envelope-names-the-created-objects-identifier-uid-not-id), [#136](#136-list-reads-with-a-plain-fields-selection-are-answered-by-the-gist-engine-an-extra-gist-true-key-a-reordered-pager-and-a-nextpage-downgraded-to-http-behind-tls), [#147](#147-an-anonymous-web-api-read-without-x-requested-with-is-redirected-to-the-login-page-on-243-over-http-behind-tls) | 1 | 2 | 2 | 2 | not yet |
| [Maintenance API](#maintenance-api) | [#126](#126-post-apimaintenance-answers-success-to-any-query-flag-name-real-or-invented-while-the-path-form-refuses-an-unknown-name) | 1 | 1 | 1 | 1 | not yet |
| [Scheduler job notifications](#scheduler-job-notifications) | [#143](#143-2432-and-244-clear-a-failed-jobs-notification-feed-about-a-second-after-its-terminal-row), [#160](#160-2427-posts-a-failed-data-value-imports-terminal-notification-at-level-info) | 0 | 1 | 1 | 1 | not yet |
| [Container image (2.44)](#container-image-244) | [#135](#135-the-244-image-has-no-shell-and-never-reads-java_opts-and-trackedentityattributeconfidential-is-gone-from-the-schema) | 0 | 0 | 0 | 1 | not yet |
| **All groups** | 159 issues | **95** | **125** | **136** | **122** |

## How to add an issue

- When DHIS2 behaviour surprises you, add an issue. Do not pre-filter: recording it and later closing it
  as working as intended is cheaper than rediscovering it.
- Give it the next free number and put it in the group it belongs to. Create a new group only for a new
  root cause or DHIS2 component, with a Summary written as an upstream ticket description, a Versions
  affected line and a Reported line.
- Present the issue's fields in this order: Versions (Observed on, then one status line per release
  retest), Repro (copy-pasteable), Expected, Actual, Impact, Workaround in this repo, then any verifier,
  fix criterion or DHIS2 source pointer (class / error code / config key).
- Update the status table: the group's member list and its per-release counts.
- This file holds live issues only. Once an issue is fixed on every supported major, it comes out of
  the file, and its number is not reused.

## OpenAPI document (v41 / v42 / v43 / v44)

**Summary.** The OpenAPI document served at `/api/openapi/openapi.json` does not describe the API the same server runs. Polymorphic properties are emitted as bare `oneOf`s with no `discriminator`, enums and types disagree with what the handlers accept or return, request bodies and component schemas are missing, export routes declare their request-parameter bag as their response, `info.version` is a constant rather than the build's version, and one image builds a different document on each boot. An API client generated from the document, or validated against it, rejects valid traffic or accepts invalid traffic, and has to carry a hand-written patch per finding. The document facts, the per-major findings table and the repros below were verified against the live document of each pinned release.

**Versions affected:** 2.41.10 (13 of 20), 2.42.7 (15 of 20), 2.43.2 (18 of 20), 2.44-SNAPSHOT `c48aedc` (14 of 20). Not retested or inconclusive: 3 on 2.41.10, 4 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#13](#13-outlierdetectionalgorithm-oas-enum-reports-mod_z_score-but-dhis2-rejects-that-value-at-runtime), [#14](#14-oas-routeauth-is-a-oneof-with-no-discriminator--and-the-auth-scheme-schemas-are-missing-their-jackson-type-field), [#15](#15-oas-emits-jobconfigurationjobparameters-and-webmessageresponse-as-undiscriminated-oneofs), [#28](#28-openapi-relativeperiods-schema-exposes-45-boolean-fields-instead-of-an-enum), [#42](#42-get-apisystemsettings-returns-keyanalysisdisplayproperty-name-lowercase--generated-systemsettings-enum-rejects-it), [#49](#49-v43-datavaluefollowuprequestperiod-is-typed-as-an-object-but-the-wire-accepts-a-string), [#51](#51-apitokenexpire-is-optional-in-the-openapi-document-and-required-by-apischemas-so-the-two-introspection-surfaces-disagree-on-whether-a-non-expiring-pat-is-representable), [#52](#52-no-version-invariant-generated-oauth2-client-schema-v41-emits-only-the-array-typed-oauth2client-v42v43-only-the-comma-string-dhis2oauth2client), [#80](#80-apicompletedatasetregistrations-has-no-component-schema-in-the-openapi-document), [#94](#94-apiopenapiopenapijson-types-the-same-id-reference-under-two-different-component-names-on-243x), [#95](#95-categoryoptionaggregationtype-is-schema-typed-boolean-on-2431-while-every-sibling-says-constant), [#100](#100-the-openapi-document-routes-put-apitypeuidsharing-for-23-types-whose-schema-says-shareable-false-and-the-refusal-blames-data-sharing), [#122](#122-the-openapi-documents-infoversion-reads-242-on-a-2431-server), [#123](#123-the-v41-openapi-document-keeps-api-in-servers0url-and-spells-every-path-key-unprefixed-and-path-is-either-ignored-or-silently-empty), [#133](#133-one-image-builds-a-different-openapi-document-and-apischemas-on-each-boot-colliding-members-resolve-in-no-fixed-order), [#144](#144-get-apimetadatadependencies-is-documented-to-answer-metadataexportparams-the-request-parameter-bag-not-the-export-bundle-it-returns), [#148](#148-importconflictsconflicts-is-documented-as-a-boolean-while-the-wire-carries-the-list-of-conflicts), [#155](#155-v41-and-v42-type-datavaluefollowuprequestdataelement-as-a-data-set-uid), [#156](#156-the-openapi-document-types-about-ninety-responses-as-typeany-which-is-not-an-openapi-30-type), [#157](#157-the-openapi-document-keys-117-to-122-paths-with-a-operationname-fragment-which-no-client-can-call).

Every entry in this file that makes a claim about `/api/openapi/openapi.json` is checked against
the **live** document of each pinned release, read from a stock `dhis2/core` container with
`admin:district`. The v41 and v42 columns come from the 2026-09-10/11 sweep: `2.41.10` revision
`1a3484f` (build `2026-09-08T07:37:45.000`) and `2.42.6` revision `dd8bdbb` (build
`2026-08-26T14:23:02.000`). The v43 column was re-checked on 2026-10-06 against `2.43.2` revision
`13927ae` (build `2026-10-05T12:32:49.000`), the v43 pin from that date, on a local stack restored
from the seeded v43 dump; where `2.43.2` answers differently from `2.43.1` revision `9cbfbf3`, the
row says so. On each server both document URLs —
`/api/openapi/openapi.json` and `/api/openapi.json` — answer 200 and are byte-identical (same size,
same md5, same sha256), so either is fine in a repro. Every pointer below is written in its own
major's spelling, because **v41 keys its paths without the `/api` prefix** (#123).

Against the committed `2.43.1` capture, the `2.43.2` document adds one path
(`/api/auth/updatePassword`), one schema (`UpdatePasswordRequest`), the properties `notesLabel`,
`relationshipsLabel` and `trackedEntityAttributesLabel` (with their `display*` variants) on `Program`
and `ProgramParams`, `SystemSettings.jobsRescheduleAnalyticsAfterMinutes`,
`TrackerRelationship.deleted` and an `enrollmentStatus` parameter on the
`/api/analytics/trackedEntities/query/{trackedEntityType}` routes. Four fresh boots of
`dhis2/core:2.43.2.0` on an empty database disagree on fewer pointers than `2.43.1` did (#133).

On 2026-10-27 every v42 entry was re-read against the live document of `2.42.7` revision `633b694`
(build `2026-10-20T10:10:33.000`, the v42 pin from that date; 7 210 887 bytes, 1775 paths, 931
schemas, `info.version` `2.42`) and play's `stable-2-42-7`. The v42 column below keeps the 2.42.6
readings except where a cell names 2.42.7; each entry's 2.42.7 status line has the detail.

The `v44` column is the v44 preview, `2.44-SNAPSHOT` revision `c48aedc` (build
`2026-10-06T10:02:50.000`), re-verified on 2026-10-06 against a local
`dhis2/core-dev@sha256:4807b025...` container. Its two document URLs are byte-identical as well
(7 012 661 bytes, sha256 `24d38ad17f29227aa7ef61cda358b7ce9bbc7536ee711d3b32f9e76c702dbea1`). Against
the previous preview build (revision `b732899`, build `2026-09-24T11:27:43.000`) the document gains
`GET /api/metadata/dependencies` (#144), a `409` response on `POST /api/organisationUnits/merge`,
`description`, `descriptionUrl` and `image` on `ExternalMapLayer`, `objectsExportWithDependencies` on
`MetadataExportParams`, and eight `ErrorCode` values (`E1505`, `E1552`, `E6024`, `E6026`, `E6028`,
`E6029`, `E7264`, `E7265`). The audited boot differs from the committed capture of another boot only
in pointers #133 lists: `TrackerEventParams/required` and the `oneOf` order of the `/api/files/script`,
`/api/files/style` and `/api/files/style/external` responses.

### Document facts

| fact | `2.41.10` (rev `1a3484f`) | `2.42.6` (rev `dd8bdbb`) | `2.43.2` (rev `13927ae`) | `2.44-SNAPSHOT` (rev `c48aedc`) |
| --- | --- | --- | --- | --- |
| `openapi` / `info.title` | `3.0.0` / `DHIS2 API` | `3.0.0` / `DHIS2 API` | `3.0.0` / `DHIS2 API` | `3.0.0` / `DHIS2 API` |
| `info.version` | `2.41` | `2.42` | `2.42` — a 2.43.2 server labelling its document `2.42` (#122) | `2.42` — a 2.44-SNAPSHOT server labelling its document `2.42`, as 2.43.2 does (#122) |
| `paths` | 1902 | 1775 | 1781 | 1791 |
| `components.schemas` | 594 | 931 | 926 | 933 |
| `servers[0].url` | `http://localhost:8080/api` | `http://localhost:8080/` | `http://localhost:8080/` | `http://localhost:8080/` |
| path-key prefix | none — `/dataValues/`, `/tracker/events/` | `/api` — `/api/dataValues/` | `/api` — `/api/dataValues/` | `/api` — `/api/dataValues/` |
| `tags` | 13, all named and described (`analytics`, `data`, `integration`, `login`, `management`, `messaging`, `metadata`, `query`, `synthetic`, `system`, `tracker`, `ui`, `user`) | no `tags` key at all | no `tags` key at all | no `tags` key at all |
| Spring/JDK-internal schema names | 12 of the 594: `ApplicationContext`, `AutowireCapableBeanFactory`, `BeanFactory`, `Environment`, `File`, `GrantedAuthority`, `InputStream`, `InputStreamResource`, `JsonObject`, `JsonTypedAccessStore`, `JsonValue`, `RedirectView` — entering through two API-surface properties, `Notification.value` (`JsonValue`) and `RedirectView.applicationContext` (`ApplicationContext`); nine of them are placeholders carrying `"The actual type is unknown. (Java type was: …)"` | not observed | not observed | not observed |
| document size | 9 704 603 bytes | 7 211 107 bytes | 6 943 119 bytes (sha256 `44909270d180159d56a674671382ca540836edc2edf28913968e880f8d6df563`); the boots that draw the boolean `aggregationType` answer 6 943 055 (#133) | 7 012 661 bytes |

v41's document is the largest of the three on the fewest schemas, because it inlines shapes the
later majors hoist into named components — which is also why several entries below land on a
different schema name, or on no name at all, when read on v41.

Behind play's TLS proxy, `servers[0].url` is `http://play.im.dhis2.org/<channel>/` on `2.42.6`,
`2.43.1`, `2.43.2` (`stable-2-43-2`) and 2.44 alike, so the document says `http://` where the caller
used `https://`. `2.43.2` and 2.44 carry the same five path keys outside `/api` as the 2.43.1 capture (`/`, `/api`,
`/dhis-web-apps/apps-bundle.json`, `/login.html`, `/login/**`) and the same four placeholder schemas
carrying "Java type was" (`Object`, `DataValueHistory`, `MinMaxValueDeleteRequest`,
`MinMaxValueUpsertRequest`).

### Findings

`n/a` means the entry's premise does not exist on that major (a schema that is absent, a route that
is not mounted, or the correct side of a per-major split). `(capture)` means the verdict comes from the committed
`generated/v{N}/openapi.json` capture of that pin, not from a live server.

| n | v41 | v42 | v43 | v44 | what the document says | what the server does | pointer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 13 | STILL | FIXED (2.42.7) | FIXED | FIXED | `algorithm` accepts `MOD_Z_SCORE` | on 2.41.10, 2.42.6 and 2.43.1 `algorithm=MOD_Z_SCORE` answers `400 "Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]"`; `MODIFIED_Z_SCORE` answers 200. On 2.43.2 and 2.44 each endpoint binds its own enum: `/api/analytics/outlierDetection` takes `AnalyticsOutlierDetectionAlgorithm` (`MODIFIED_Z_SCORE`) and `/api/outlierDetection` takes `OutlierDetectionAlgorithm` (`MOD_Z_SCORE`) | v42/v43 `#/components/schemas/OutlierDetectionAlgorithm/enum`; v41 has no such schema and inlines the enum at `#/components/schemas/OutlierDetectionMetadata/properties/algorithm` |
| 14 | PARTIAL | STILL | STILL | STILL | a `oneOf` of auth schemes with no `discriminator`; on v42/v43 no variant declares a wire tag either | accepts and stores `{"type":"http-basic","username":…,"password":…}` | `#/components/schemas/Route/properties/auth`, `#/components/schemas/HttpBasicAuthScheme` — v41 declares `type` on all four variants and has no `OAuth2ClientCredentialsAuthScheme`; v42/v43 declare five variants and no `type` on any |
| 15 | PARTIAL | STILL | STILL | STILL | `jobParameters` is a bare `oneOf` (23 variants on v41 and v42, 22 on v43) with no `discriminator`; `WebMessage.response` is a bare `oneOf` of 17 on v42/v43 and the bare `{"type":"object"}` on v41 | the wire carries one concrete shape per job type and per response | `#/components/schemas/JobConfiguration/properties/jobParameters`, `#/components/schemas/WebMessage/properties/response` |
| 28 | STILL | STILL | STILL | STILL | 45 separate boolean properties, no singular `RelativePeriod` schema | a caller names one relative period | `#/components/schemas/RelativePeriods/properties`; `Visualization.relativePeriods`, `EventVisualization.relativePeriods` and (v41, v42, v44) `MapView.relativePeriods` all `$ref` the bag |
| 39 | STILL | n/a | n/a | n/a | `OAuth2Client.cid` is a string, `grantTypes` and `redirectUris` are arrays, and there is no `clientId` | the wire requires exactly that, and refuses `clientId` with `409 E4000 "Missing required property \`cid\`"` | `#/components/schemas/OAuth2Client` |
| 42 | STILL | STILL | STILL | STILL | the display-property enum is `["NAME","SHORTNAME"]` | `GET /api/systemSettings` returns `"name"` | v42/v43 `#/components/schemas/DisplayProperty/enum`, `$ref`ed from `SystemSettings.keyAnalysisDisplayProperty`; v41 has neither `DisplayProperty` nor `SystemSettings` and lands the same enum on `#/components/schemas/UserSettings/properties/analysisDisplayProperty` |
| 49 | n/a | n/a | STILL | STILL | v43 types the follow-up period as an inline object; v41 and v42 type it `{"type":"string","format":"period"}` | the wire accepts the ISO period string on every major; on 2.43.2 the document's own object shape `{"id":"202501"}` is refused `409 E2033 "Follow-up must be specified"`, and on 2.44 `{"id":"199001"}` is refused, `400 E8100 "Value #0 period not defined in group or value"` on rev `c48aedc` (`409 E2033` on `b732899`) | `#/components/schemas/DataValueFollowUpRequest/properties/period`; no `DataValueFollowUpRequestPeriod` component exists on any major |
| 50 | STILL | STILL | STILL | STILL | parameters are `["cc","co","comment","cp","de","ds","followUp","force","ou","pe","value"]`, with nothing named `attributeOptionCombo` or `aoc` | the attribute option combo is addressable only through `cc` + `cp`; `attributeOptionCombo=` is ignored and the value lands on the default combo | v43 `#/paths/~1api~1dataValues~1/post/parameters`; v42 `#/paths/~1api~1dataValues~1%23saveDataValue/post/parameters`; v41 `#/paths/~1dataValues~1%23saveDataValue/post/parameters` (its plain `/dataValues/` `post` declares zero parameters) |
| 51 | STILL | STILL | STILL | STILL | `expire` is an optional `{"type":"integer","format":"int64"}`; `required` is `["type"]` | `/api/schemas/apiToken` reports the same field `"required": true`; a POST without it answers 201 and fills a 30-day expiry, and a full-object PUT without it is refused `409 E4000` | `#/components/schemas/ApiToken/required` |
| 52 | STILL | STILL | STILL | STILL | two different schemas for one resource: `OAuth2Client` (v41, `cid`, array-typed) and `Dhis2OAuth2Client` (v42/v43, `clientId`, every multi-valued field `{"type":"string"}`); neither major declares the other | each wire matches its own major (#117) | v41 `#/components/schemas/OAuth2Client`; v42/v43 `#/components/schemas/Dhis2OAuth2Client` |
| 80 | STILL | STILL | STILL | STILL | `post` carries no `requestBody`, and no schema name contains `CompleteDataSetRegistration` | the endpoint takes a registration payload with `dataSet`, `period`, `organisationUnit`, `attributeOptionCombo`, `date`, `storedBy`, `completed` | v42/v43 `#/paths/~1api~1completeDataSetRegistrations~1/post/requestBody`; v41 `#/paths/~1completeDataSetRegistrations~1/post/requestBody` (v41 carries only `CompleteStatusDto`, v42 also `CompletenessMethod`, v43 also `DataSetCompletionDto`, which belongs to another route) |
| 91 | PARTIAL | PARTIAL | STILL | STILL | 40 parameters declared on v41 and 42 on v42/v43, **none** marked `required`; `enrollments` is declared and the singular `enrollment` is not | v43 and 2.44 refuse every request without `program` with a Tomcat `400 text/html`; v41 and v42 answer `200 application/json`. On all three, `enrollment=` is accepted and ignored — 200 events across 102 enrollments against 2 for `enrollments=` | v42/v43 `#/paths/~1api~1tracker~1events~1/get/parameters`; v41 `#/paths/~1tracker~1events~1/get/parameters` |
| 94 | n/a | n/a | STILL | STILL | v43 types `ProgramRule.program` as `IdentifiableObject` and `programRuleActions.items` as `BaseIdentifiableObject`, and the two components genuinely differ; v42 uses `BaseIdentifiableObject` on both sides; v41 inlines an anonymous `{id}` object on both | the wire carries `{"program":{"id":"IpHINAT79UW"},"programRuleActions":[{"id":"v434s5YPDcP"}]}` on every major | `#/components/schemas/ProgramRule/properties/program` against `…/properties/programRuleActions/items` |
| 95 | n/a | n/a | STILL | not reproduced (5 boots) | on some boots `aggregationType` is `$ref: AggregationType`, on others `{"type":"boolean"}`; three boots of one 2.43.1 image on one empty database gave `$ref`, `$ref`, `boolean`, and four boots of 2.43.2 gave `boolean`, `$ref`, `boolean`, `$ref` | reads omit `aggregationType` on every category option (`2.42.6`, `2.43.1`, `2.43.2`, 2.44); what moves is the declared type, and `/api/schemas/categoryOption` flips between `CONSTANT` and `BOOLEAN` on the same boots | `#/components/schemas/CategoryOption/properties/aggregationType`, `#/components/schemas/CategoryOptionParams/properties/aggregationType` (see #133) |
| 98 | INVERTED | PARTIAL | PARTIAL | PARTIAL | all three declare 37 parameters, 30 of them as `TrackedEntityRequestParams.*` `$ref`s; v41 additionally declares the **singular** `TrackedEntityRequestParams.trackedEntity`, which v42 and v43 do not | v41 honours the singular (1 entity where v42/v43 return the whole 50-row page); on every major an invented `totallyBogusParam=` is swallowed and returns the whole page | v42/v43 `#/paths/~1api~1tracker~1trackedEntities~1/get/parameters`; v41 `#/paths/~1tracker~1trackedEntities~1/get/parameters` |
| 99 | INVERTED | FIXED | STILL | STILL | v41 declares `[["ou",true],["program",true],["trackedEntity",false],["trackedEntityInstance",false]]`, v42 `[["orgUnit",null],["ou",null],["program",true],["trackedEntity",true]]`, v43 `[["orgUnit",true],["program",true],["trackedEntity",true]]`; every one declares `application/json` for its `400` | each binder matches its own document, so the spelling that binds differs per major; on v41 and v43 the other spelling draws a Tomcat `400 text/html`, a body shape no document mentions | v42/v43 `#/paths/~1api~1tracker~1ownership~1transfer/put/parameters`; v41 `#/paths/~1tracker~1ownership~1transfer/put/parameters` |
| 100 | STILL | STILL | STILL | STILL | `put <Type>.setSharing` routes with responses `["204","403","404"]` for types whose `/api/schemas` entry says `shareable: false` — 24 of 80 routed writes on v41 and v42, 23 of 79 on v43, 23 of 78 on 2.44 (no `sms` sharing route) | `GET /api/sharing?type=organisationUnit` answers `409 "Type organisationUnit is not supported."` and the routed `PUT` answers `409 E3016 "Data sharing is not enabled for this object"` for every access string | v42/v43 `#/paths/~1api~1organisationUnits~1{uid}~1sharing/put`; v41 `#/paths/~1organisationUnits~1{uid}~1sharing/put` |
| 122 | n/a | n/a | STILL | STILL | `info.version` is `2.42` | the server is `2.43.2` or `2.44-SNAPSHOT`; `/api/system/info` is the only surface that says so | `#/info/version` |
| 123 | STILL | PARTIAL (2.42.7: `?path=` ignored) | PARTIAL (2.43.2: `?path=` ignored) | n/a | v41 puts `/api` in `servers[0].url` and spells every path key unprefixed; v42 and v43 put it in the path keys | `?path=/api/routes` on v41 answers a well-formed **empty** document (891 bytes) with 200 and no diagnostic, while `?path=/routes` is ignored and returns all 1902 paths; `?path=` is ignored on v42 as well | `#/servers/0/url` against the `#/paths` keys |
| 133 | STILL (paths only) | STILL | STILL | STILL | a different document on each boot of one image: where two members collide, the winner changes | one API, served identically every time | 2.43.2 (four boots): `CategoryOption.aggregationType`, `CategoryOptionParams.aggregationType` (with their `required` lists), `Instant/oneOf` order, the operationId of `POST /api/dataSets/{uid}/form`, and the `oneOf` order of the `/api/files/script`, `/api/files/style` and `/api/files/style/external` responses; 2.43.1: the same two `aggregationType` properties, `Instant/oneOf` order, `required` on `ObjectReport`, `TypeReport`, `Grid`, `MetadataExportParams`; 2.42.6: `Page/properties/items`, `EntityType` present or absent, `SchemaObject/properties/$ref/type`; every major but 2.43.2: parameters of `outlierDetection` and `trackedEntities/query` (e.g. `headers` as a string array or as `{"type":"boolean","default":[]}`); 2.44-SNAPSHOT `c48aedc` (five boots): `Instant/oneOf` order, `required` on `MetadataExportParams` and `TrackerEventParams` (with or without `eventDataValues`, `uid`, `defaultFilter`, `skipCreatedAndLastUpdated`), the operationId of `POST /api/dataSets/{uid}/form` (`DataSet.updateCustomDataEntryFormHtml+updateCustomDataEntryFormJson`, with or without a repeated `+updateCustomDataEntryFormHtml`), the `oneOf` order of the `/api/files/script`, `/api/files/style` and `/api/files/style/external` responses, and `enrollmentStatus` on the 16 `analytics/trackedEntities/{query,aggregate}` routes, a string array on some boots and `{"type":"boolean","default":[]}` on others (`programStatus` on the same routes reads `{"type":"boolean","default":[]}` on every boot); `b732899` also moved `required` on `RelationshipItemParams` and `TrackedEntityParams` |
| 144 | STILL (capture) | STILL (capture) | STILL (capture) | STILL | the `200` of `/api/metadata/` and of `/api/{categoryCombos,dashboards,dataElementGroups,dataSets,optionSets,programs}/{uid}/metadata` (7 routes on v41 to v43), and on 2.44 also of the new `GET /api/metadata/dependencies`, is `$ref: MetadataExportParams`, the request-parameter bag (`classes`, `defaults`, `inclusionStrategy`, ...); the new route's `objects` parameter is optional and its only response is that `200` | every one answers a metadata export bundle (`system` plus resource collections); `/api/metadata/dependencies` refuses a call without `objects` with `409 E6028` and takes only `optionSet:<uid>` today (`409 E6029` for any other type) | `#/paths/~1api~1metadata~1dependencies/get/responses/200`, `#/paths/~1api~1dataSets~1{uid}~1metadata/get/responses/200`; v41 spells the keys without `/api` (#123) |
| 155 | STILL (capture) | STILL | n/a | n/a | `DataValueFollowUpRequest.dataElement` is `$ref UID_DataSet` on v42 and an inline UID described as a data set UID on v41 | `PUT /api/dataValues/followup` takes a data element UID | `#/components/schemas/DataValueFollowUpRequest/properties/dataElement` |
| 156 | n/a (capture) | STILL | STILL | STILL (capture) | the `200` of 89 to 92 paths, every `{uid}/{property}/gist` route among them, is `{"type":"any"}` | `any` is not an OpenAPI 3.0 type | `#/paths/~1api~1dataEntry~1metadata/get/responses/200/content/application~1json/schema` |
| 157 | STILL (capture) | STILL | STILL | STILL (capture) | 117 path keys on v41 and v42, 122 on v43 and v44, carry a `#operationName` fragment | a fragment never reaches the server, and which operation carries it is a boot draw (#133) | `#/paths/~1api~1apiToken~1%23getObjectListCsv` |

### Repros

Each block is paste-able against a stock container. `$U` is the instance base URL and
`admin:district` the stock credentials.

**13 — the outlier algorithm enum**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.OutlierDetectionAlgorithm.enum'
# 2.42.6 / 2.43.1 / 2.43.2 -> ["Z_SCORE","MIN_MAX","MOD_Z_SCORE","INVALID_NUMERIC"]
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.OutlierDetectionMetadata.properties.algorithm'
# 2.41.10 -> {"type":"string","enum":["Z_SCORE","MIN_MAX","MOD_Z_SCORE","INVALID_NUMERIC"]}
curl -su admin:district "$U/api/outlierDetection?algorithm=MOD_Z_SCORE&ds=BfMAe6Itzgt&startDate=2024-01-01&endDate=2024-12-31"
# 2.41.10 / 2.42.6 / 2.43.1 -> 400 "Value 'MOD_Z_SCORE' is not valid for parameter algorithm. Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]"
# 2.43.2 -> 200 {"metadata":{"algorithm":"MOD_Z_SCORE",...}}; the same value on /api/analytics/outlierDetection,
#           whose parameter $refs AnalyticsOutlierDetectionAlgorithm ["Z_SCORE","MIN_MAX","MODIFIED_Z_SCORE"],
#           answers 400 "Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]", as the document says
```

On v42 the long name is already in the same document, in the sibling `OutlierMethod` enum
(`["IQR","STANDARD_Z_SCORE","MODIFIED_Z_SCORE"]`); v41 has no such sibling.

**14 — `Route.auth` and the auth-scheme variants**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas|.Route.properties.auth,.HttpBasicAuthScheme'
# all three -> {"oneOf":[ … ]}                       the only key is `oneOf`
# 2.41.10   -> {"type":"object","required":["password","username"],
#               "properties":{"password":{…},"type":{"type":"string"},"username":{…}}}
# 2.42.6 / 2.43.2 -> the same schema with no `type` property
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.components.schemas.Route.properties.auth.oneOf[]["$ref"]]'
# 2.41.10 -> 4 variants; 2.42.6 / 2.43.2 -> 5 (the extra one is OAuth2ClientCredentialsAuthScheme,
#            which omits `scopes`)
```

`RouteParams.auth` and `WebhookTarget.auth` carry no `discriminator` either, on every major.

**15 — `jobParameters` and `WebMessage.response`**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.components.schemas|(.JobConfiguration.properties.jobParameters|keys,(.oneOf|length)),.WebMessage.properties.response]'
# 2.41.10 -> [["oneOf"],23,{"type":"object"}]        WebMessage.response is not a oneOf at all
# 2.42.6  -> [["oneOf"],23,{"oneOf":[ …17… ]}]
# 2.43.2  -> [["oneOf"],22,{"oneOf":[ …17… ]}]
```

`ImportOptions` appears twice in the v41 `jobParameters` list.

**28 — `RelativePeriods`**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.components.schemas.RelativePeriods.properties|[length,(map(.type)|unique)]'
# all three -> [45,["boolean"]]
curl -su admin:district $U/api/openapi/openapi.json | jq '.components.schemas|has("RelativePeriod")'
# all three -> false
```

**39 — the v41 OAuth2 client shape**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.OAuth2Client.properties|{cid,grantTypes,redirectUris}'
# 2.41.10 -> {"cid":{"type":"string"},
#             "grantTypes":{"type":"array","items":{"type":"string"}},
#             "redirectUris":{"type":"array","items":{"type":"string"}}}
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.OAuth2Client|has("required")'
# 2.41.10 -> false        while the wire refuses a body without `cid` with 409 E4000
```

The full v41 property list is `access, attributeValues, cid, code, created, createdBy, displayName,
favorite, favorites, grantTypes, href, id, lastUpdated, lastUpdatedBy, name, redirectUris, secret,
sharing, translations, user` — no `clientAuthenticationMethods`, no `scopes`.

**42 — the display-property enum**

```bash
curl -su admin:district $U/api/systemSettings | jq .keyAnalysisDisplayProperty
# all three -> "name"
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas|has("DisplayProperty"),has("SystemSettings")'
# 2.42.6 / 2.43.2 -> true true     (DisplayProperty is ["NAME","SHORTNAME"])
# 2.41.10         -> false false
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.UserSettings.properties.analysisDisplayProperty'
# 2.41.10 -> {"type":"string","enum":["NAME","SHORTNAME"]}
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.paths."/systemSettings/".get.responses."200".content'
# 2.41.10 -> a free map: {"type":"object","additionalProperties":{"oneOf":[string,number,boolean]}}
```

**49 — the follow-up request's period**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.components.schemas|.DataValueFollowUpRequest.properties.period,has("DataValueFollowUpRequestPeriod")'
# 2.41.10 / 2.42.6 -> {"type":"string","format":"period"}  false
# 2.43.2           -> {"type":"object","properties":{"id":{"type":"string","format":"period"}}}  false
```

**50 — no attribute option combo parameter on `/api/dataValues`**

```bash
# v43:
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.paths."/api/dataValues/".post.parameters[].name]'
# v42:
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.paths."/api/dataValues/#saveDataValue".post.parameters[].name]'
# v41:
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.paths."/dataValues/#saveDataValue".post.parameters[].name]'
# all three -> ["cc","co","comment","cp","de","ds","followUp","force","ou","pe","value"]
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.components.parameters|keys[]|select(test("DataValueQueryParams"))]'
# all three -> DataValueQueryParams.{cc,co,cp,de,ou,pe}
```

**51 — `ApiToken.expire`**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas.ApiToken|.required,.properties.expire'
# all three -> ["type"]  {"type":"integer","format":"int64"}
curl -su admin:district $U/api/schemas/apiToken.json | jq -c '.properties[]|select(.name=="expire")|{required,propertyType}'
# all three -> {"required":true,"propertyType":"NUMBER"}
```

**52 — two schemas for one OAuth2 client resource**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.components.schemas|has("OAuth2Client"),has("Dhis2OAuth2Client")'
# 2.41.10         -> true false
# 2.42.6 / 2.43.2 -> false true
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.components.schemas.Dhis2OAuth2Client.properties|{clientId,authorizationGrantTypes,redirectUris}'
# 2.42.6 / 2.43.2 -> every one {"type":"string"}
```

**80 — `/api/completeDataSetRegistrations` has no request body**

```bash
# v42/v43:
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '(.paths."/api/completeDataSetRegistrations/".post|has("requestBody")),[.components.schemas|keys[]|select(test("teDataSetReg"))]'
# v41:
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '(.paths."/completeDataSetRegistrations/".post|has("requestBody")),[.components.schemas|keys[]|select(test("teDataSetReg"))]'
# all three -> false []
```

**91 — `/api/tracker/events` parameters and the `program` demand**

```bash
curl -so/dev/null -w '%{http_code} %{content_type}\n' -su admin:district $U/api/tracker/events
# 2.41.10 / 2.42.6 -> 200 application/json
# 2.43.2           -> 400 text/html      (Tomcat: Required parameter 'program' is not present.)
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/api/tracker/events/".get.parameters[]|.name//.["$ref"]]|length'   # v42/v43 -> 42
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/tracker/events/".get.parameters[]|.required]|unique'              # v41 -> [null]
for q in enrollment enrollments; do
  curl -sgu admin:district "$U/api/tracker/events?program=IpHINAT79UW&$q=GIsJb4sB2XH&pageSize=200&fields=event" \
    | jq "\"$q \"+(.events|length|tostring)"
done
# all three -> "enrollment 200"   "enrollments 2"
```

**94 — one `{id}` shape under two component names**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.components.schemas.ProgramRule.properties|{p:(.program["$ref"]//"inline"),a:(.programRuleActions.items["$ref"]//"inline")}'
# 2.41.10 -> {"p":"inline","a":"inline"}
# 2.42.6  -> both "#/components/schemas/BaseIdentifiableObject"
# 2.43.2  -> {"p":".../IdentifiableObject","a":".../BaseIdentifiableObject"}
```

**95 — `categoryOption.aggregationType`**

```bash
curl -su admin:district $U/api/schemas/categoryOption.json \
  | jq -c '.properties[]|select(.name=="aggregationType")|{propertyType,n:(.constants|length)}'
# all three, every reachable instance -> {"propertyType":"CONSTANT","n":21}
```

The `BOOLEAN` reading needs `dhis2/core:2.43.1.0` or `2.43.2.0` booted against an **empty** database,
before any metadata import; on `2.43.2` two of four such boots drew it.

**98 — declared parameters on `/api/tracker/trackedEntities`**

```bash
# v42/v43:
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/api/tracker/trackedEntities/".get.parameters[]|.name//.["$ref"]|select(test("trackedEntit"))]'
# v41:
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/tracker/trackedEntities/".get.parameters[]|.name//.["$ref"]|select(test("trackedEntit"))]'
# 2.41.10 declares TrackedEntityRequestParams.trackedEntity (singular); v42/v43 do not
curl -sgu admin:district "$U/api/tracker/trackedEntities?program=IpHINAT79UW&ouMode=ACCESSIBLE&trackedEntity=w9wDBv99aRt&fields=trackedEntity" | jq '.trackedEntities|length'
# 2.41.10 -> 1 ;  2.42.6 / 2.43.2 -> 50
curl -sgu admin:district "$U/api/tracker/trackedEntities?program=IpHINAT79UW&ouMode=ACCESSIBLE&totallyBogusParam=x&fields=trackedEntity" | jq '.trackedEntities|length'
# all three -> 50
```

**99 — the ownership-transfer parameter**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/api/tracker/ownership/transfer".put.parameters[]|[.name,.required]]'   # v42/v43
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '[.paths."/tracker/ownership/transfer".put.parameters[]|[.name,.required]]'       # v41
# 2.41.10 -> [["ou",true],["program",true],["trackedEntity",false],["trackedEntityInstance",false]]
# 2.42.6  -> [["orgUnit",null],["ou",null],["program",true],["trackedEntity",true]]
# 2.43.2  -> [["orgUnit",true],["program",true],["trackedEntity",true]]
Q='trackedEntity=aaaaaaaaaaa&program=bbbbbbbbbbb'
curl -so/dev/null -w '%{http_code} %{content_type}\n' -su admin:district -XPUT "$U/api/tracker/ownership/transfer?$Q&ou=ccccccccccc"
curl -so/dev/null -w '%{http_code} %{content_type}\n' -su admin:district -XPUT "$U/api/tracker/ownership/transfer?$Q&orgUnit=ccccccccccc"
# 2.43.2  -> ou: 400 text/html   orgUnit: 404 application/json
# 2.41.10 -> ou: 200 application/json (#121)   orgUnit: 400 text/html
# 2.42.6  -> both 404 application/json
```

**100 — sharing writes routed for non-shareable types**

```bash
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.paths."/api/organisationUnits/{uid}/sharing".put|{operationId,r:(.responses|keys)}'   # v42/v43
curl -su admin:district $U/api/openapi/openapi.json \
  | jq -c '.paths."/organisationUnits/{uid}/sharing".put|{operationId,r:(.responses|keys)}'       # v41
# all three -> {"operationId":"OrganisationUnit.setSharing","r":["204","403","404"]}
curl -su admin:district $U/api/schemas/organisationUnit.json | jq .shareable          # all three -> false
curl -su admin:district "$U/api/sharing?type=organisationUnit&id=ImspTQPwCqd"
# all three -> 409 "Type organisationUnit is not supported."
curl -su admin:district -XPUT -H 'Content-Type: application/json' \
  "$U/api/organisationUnits/ImspTQPwCqd/sharing" -d '{"object":{"publicAccess":"--------"}}'
# all three -> 409 E3016 "Data sharing is not enabled for this object"
```

Five of the routed plurals — `apiTokens`, `dimensions`, `identifiableObjects`, `messages`, `sms` —
have no `/api/schemas` entry at all, so for those there is not even a `shareable` flag to check the
route against. 2.44 routes no `sms` sharing write, so it has four.

**122 / 123 — document identity and path-key spelling**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.info, .servers, (.paths|keys|.[0:2])'
# 2.41.10 -> {"title":"DHIS2 API","version":"2.41"}  [{"url":"http://localhost:8080/api"}]
#            ["/32/tracker/trackedEntities/{uid}","/access"]
# 2.42.6  -> {"title":"DHIS2 API","version":"2.42"}  [{"url":"http://localhost:8080/"}]  ["/api/access", …]
# 2.43.2  -> {"title":"DHIS2 API","version":"2.42"}  [{"url":"http://localhost:8080/"}]  ["/api/access", …]
curl -su admin:district $U/api/system/info | jq -c '{version,revision}'
# 2.43.2 -> {"version":"2.43.2","revision":"13927ae"}

curl -su admin:district "$U/api/openapi/openapi.json?path=/api/routes" | wc -c     # 2.41.10 -> 891 (empty, 200)
curl -su admin:district "$U/api/openapi/openapi.json?path=/routes" | jq '.paths|length'          # 2.41.10 -> 1902
curl -su admin:district "$U/api/openapi/openapi.json?path=/api/messageConversations" | jq '.paths|length'  # 2.42.6 -> 1775
```

**144 — the export routes declare the parameter bag as their answer**

```bash
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.paths."/api/metadata/dependencies".get|{p:[.parameters[]|{name,required,schema}],r:(.responses|map_values(.content."application/json".schema))}'
# 2.44 -> {"p":[{"name":"objects","required":null,"schema":{"type":"array","items":{"type":"string"}}}],"r":{"200":{"$ref":"#/components/schemas/MetadataExportParams"}}}
curl -su admin:district $U/api/openapi/openapi.json | jq -c '[.paths|to_entries[]|select(.value.get.responses."200".content."application/json".schema["$ref"]=="#/components/schemas/MetadataExportParams")|.key]|length'
# 2.44 -> 8; the committed v41 / v42 / v43 captures -> 7
curl -su admin:district "$U/api/metadata/dependencies?objects=optionSet:OGmE3wUMEzu" | jq -c keys
# -> ["optionSets","options","system"]   an export bundle, not MetadataExportParams
curl -su admin:district "$U/api/metadata/dependencies?objects=dataSet:BfMAe6Itzgt" | jq -c '{httpStatusCode,errorCode,message}'
# -> {"httpStatusCode":409,"errorCode":"E6029","message":"Type `dataSet` is not yet available for multi-object dependency export, ... Available types: optionSet"}
```

### Root causes as far as they are visible from outside

- **#14 and #15 are one generator gap.** springdoc is not projecting Jackson `@JsonTypeInfo` /
  `@JsonSubTypes` into OpenAPI `discriminator` syntax, so every polymorphic property emits a bare
  `oneOf`. The same absence shows on `Route.auth`, `RouteParams.auth`, `WebhookTarget.auth`,
  `JobConfiguration.jobParameters` and `WebMessage.response`. One generator fix closes both entries
  and all five properties. The `type` property that v41's auth schemes carry and v42/v43's do not is
  a second, separate loss in the same area, and it runs forward in version order.
- **#91, #98 and #99 are one binding gap.** Tracker query parameters are bound by Spring
  `@RequestParam` binding that neither refuses an unknown name nor produces a DHIS2 `WebMessage` for
  a missing required one. That yields all three symptoms at once: unknown names swallowed silently
  (`totallyBogusParam`, the singular `enrollment=`), `required` flags in the document that do not
  match what the binder enforces (42 parameters declared, none required, while the server refuses
  every request without `program`), and a `MissingServletRequestParameterException` escaping the
  handler chain so the servlet container writes an HTML page where the document promises
  `application/json`. The per-major parameter names on the ownership endpoint are the same gap seen
  from the naming side.
- **The `/api` prefix moved between 2.41 and 2.42** — out of `servers[0].url` and into the path keys
  — with nothing in the document announcing it, which is what makes a pointer written for one major
  miss on another (#123).
- **Member collisions resolve in no fixed order.** Where two Java members project onto one property
  or parameter name, the one that wins changes from boot to boot of the same image, and
  `/api/schemas` moves with the document (#95, #133). That makes any single capture a sample, not
  the release's document, and it is the likeliest reading of a parameter that is a boolean with an
  array default (`headers` on 2.43.1, `programStatus` on 2.43.1, 2.43.2 and 2.44, `enrollmentStatus` on
  2.43.2, the last two on every boot sampled).
- **`info.version` is a constant, not a build fact.** A 2.43.2 server and a 2.44-SNAPSHOT server emit
  the same string a 2.42.6 server does (#122), so nothing in the document identifies the build that
  produced it; there is no patch level in `info` on any major either.

### 13. `OutlierDetectionAlgorithm` OAS enum reports `MOD_Z_SCORE` but DHIS2 rejects that value at runtime

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status on v43 (2.43.1-SNAPSHOT, dev-2-43):** NOT fixed — `OutlierDetectionAlgorithm` still declares `{Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC}` on the v43 OAS. The truncated name remains; the workaround is still required.

**Status on v41 (2.41.9-SNAPSHOT, dev-2-41):** NOT fixed, schema relocated — the standalone `OutlierDetectionAlgorithm` is absent from v41, and the same enum (still `{Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC}`) now lives inline on `OutlierDetectionMetadata.properties.algorithm`. Runtime mismatch is unchanged.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three: `MOD_Z_SCORE` answers `400 "Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]"` while the document still emits `MOD_Z_SCORE`. On `2.41.10` the enum is inlined on `OutlierDetectionMetadata.algorithm`, since that major has no standalone `OutlierDetectionAlgorithm` schema and no sibling `OutlierMethod` enum carrying the long name.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. Each outlier endpoint's parameter type now matches what it binds: `/api/analytics/outlierDetection` types `algorithm` as `AnalyticsOutlierDetectionAlgorithm` (`Z_SCORE`, `MIN_MAX`, `MODIFIED_Z_SCORE`) and answers `MOD_Z_SCORE` with 400 and `MODIFIED_Z_SCORE` with 200, while `/api/outlierDetection` takes `OutlierDetectionAlgorithm` (`Z_SCORE`, `MIN_MAX`, `MOD_Z_SCORE`, `INVALID_NUMERIC`), answers `MOD_Z_SCORE` with 200 and refuses `MODIFIED_Z_SCORE` with `400 "... Valid values are: [Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC]"`. The committed v42 and v43 documents already type the analytics endpoint's parameter as `AnalyticsOutlierDetectionAlgorithm`, so the mismatch this entry records is between that endpoint and the unrelated `OutlierDetectionAlgorithm` schema. How `/api/outlierDetection` binds `MOD_Z_SCORE` on 2.43.1 was not rechecked.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** FIXED. `/api/outlierDetection?algorithm=MOD_Z_SCORE` answers 200 with `"algorithm":"MOD_Z_SCORE"`, and `MODIFIED_Z_SCORE` there answers ``400 "Value 'MODIFIED_Z_SCORE' is not valid for parameter algorithm. Valid values are: [Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC]"``, matching `OutlierDetectionAlgorithm`; `/api/analytics/outlierDetection` takes `MODIFIED_Z_SCORE` and refuses `MOD_Z_SCORE`, matching the `AnalyticsOutlierDetectionAlgorithm` its parameter references. Each endpoint binds the enum its document declares, as on 2.44; 2.41.10 and 2.42.6 still apply.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** FIXED, as on 2.43.2. `/api/outlierDetection?algorithm=MOD_Z_SCORE` answers 200 with `"algorithm":"MOD_Z_SCORE"` and refuses `MODIFIED_Z_SCORE` with `400 "... Valid values are: [Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC]"`, matching the `OutlierDetectionAlgorithm` its parameter references; `/api/analytics/outlierDetection` refuses `MOD_Z_SCORE` and answers 200 for `MODIFIED_Z_SCORE`, matching `AnalyticsOutlierDetectionAlgorithm`. The literal criterion (`grep MOD_Z_SCORE` empty) still fails because the enum is correct for the other endpoint. 2.41.10 is the only release whose STILL was not re-read against `/api/outlierDetection`.

**Sharpening (2026-09-07):** `algorithm=MODIFIED_Z_SCORE` now answers 200 on every channel including v42 (the 2026-05-08 row recorded 409 there); `MOD_Z_SCORE`, the value the OAS emits, still answers 400 `Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]` everywhere.

**Repro:**

```bash
# OAS says MOD_Z_SCORE is valid:
grep -A4 '"OutlierDetectionAlgorithm"' packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json
#   "enum": ["Z_SCORE", "MIN_MAX", "MOD_Z_SCORE", "INVALID_NUMERIC"]

# But calling the endpoint with that value returns 400:
curl -s -u admin:district \
  'http://localhost:8080/api/analytics/outlierDetection?ds=NORMonthDS1&ou=NOROsloProv&pe=LAST_12_MONTHS&algorithm=MOD_Z_SCORE' \
  | python3 -m json.tool | head -5
# {"httpStatus":"Bad Request","httpStatusCode":400,"status":"ERROR",
#  "message":"Value 'MOD_Z_SCORE' is not valid for parameter algorithm.
#             Valid values are: [Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE]", ...}

# MODIFIED_Z_SCORE works:
curl -s -u admin:district \
  'http://localhost:8080/api/analytics/outlierDetection?ds=NORMonthDS1&ou=NOROsloProv&pe=LAST_12_MONTHS&algorithm=MODIFIED_Z_SCORE' \
  | python3 -m json.tool | head -3
# { "headers": [...], "rows": [...] }   <- 200 OK
```

**Expected:** OAS enum values match the server's actual accepted set. Either the OAS says `MODIFIED_Z_SCORE` or the server accepts `MOD_Z_SCORE`.

**Actual:** OAS `OutlierDetectionAlgorithm` enum declares `{Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC}`. The server's actual accept-list is `{Z_SCORE, MIN_MAX, MODIFIED_Z_SCORE}`. The OAS name is truncated; the server name isn't. (A second enum `OutlierMethod` in the same OAS file has `MODIFIED_Z_SCORE` — so the symbol exists upstream, but it's wired to the wrong parameter type.)

**Impact:** callers with IDE autocomplete or strict typing reach for `OutlierDetectionAlgorithm.MOD_Z_SCORE`, ship code, then get a 400 at runtime. Users who `grep` DHIS2 docs for "algorithm" values see inconsistent naming. Blocked the first run of `examples/cli/analytics_outlier_tracked_entities.sh`.

**Workaround in this repo:** CLI + examples use the string `"MODIFIED_Z_SCORE"` directly; docstrings + DHIS2_ISSUES.md entry call out the mismatch. A typed helper (`OutlierDetectionAlgorithm.MODIFIED_Z_SCORE` alias) isn't added because the enum member genuinely doesn't exist in the OAS emission — would need a post-emission patch step which is worse than the string.

**Expected improvement:** upstream, either rename the OAS enum member `MOD_Z_SCORE` → `MODIFIED_Z_SCORE`, or alias the short name server-side. Either fix unblocks typed callers.

**How to know it's fixed:** `grep MOD_Z_SCORE packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json` returns nothing after the next `d2w dev codegen` regeneration against a patched DHIS2.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_13_live_verifier`

---

### 14. OAS `Route.auth` is a `oneOf` with no discriminator — and the auth-scheme schemas are missing their Jackson `type` field

**Observed on:** DHIS2 `2.42.4` (`packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json`, DHIS2-generated Swagger spec).

**Status on v43 (2.43.1-SNAPSHOT, dev-2-43):** NOT fixed — `Route.auth` is still a bare `oneOf` on the v43 OAS, `HttpBasicAuthScheme` / `ApiTokenAuthScheme` / etc. still omit the `type` property. Our codegen spec-patch (`_patch_auth_scheme_discriminators`) fires cleanly on v43 emission too, so downstream consumers don't notice a difference.

**Status on v41 (2.41.9-SNAPSHOT, dev-2-41):** partial. springdoc now emits a `type: {type: string}` property on every `*AuthScheme` schema, but `Route.auth` is still an undiscriminated `oneOf` (no `discriminator` block on the parent property). Codegen still has to synthesise the `mapping` and tag every variant with `Literal["<tag>"]`, so the spec-patch stays. The verifier asserts on the parent `discriminator` block — the load-bearing symptom — rather than on whether the variant schemas have a `type` property.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on `2.42.6` and `2.43.1`; half absent on `2.41.10`. The missing `discriminator` holds on all three — `Route.properties.auth` has the single key `oneOf` everywhere. The second half is v42/v43-only: every v41 `*AuthScheme` does declare its Jackson `type` property (`HttpBasicAuthScheme` is `['password','type','username']`, and the other three carry the same), and v41 lists 4 variants rather than 5 because `OAuth2ClientCredentialsAuthScheme` does not exist there. The regression runs forward in version order, which the entry's uniform wording does not say.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `Route.properties.auth` is a bare `oneOf` of five variants (`HttpBasic`, `ApiToken`, `ApiHeaders`, `ApiQueryParams`, `OAuth2ClientCredentials`), none declaring a `type` property and no `discriminator`; `RouteParams.auth` and `WebhookTarget.auth` are bare `oneOf`s too. `POST /api/routes` with `"auth":{"type":"http-basic",...}` answers 201 and reads back `{"username":"u","type":"http-basic"}`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; a route posted with `"auth":{"type":"http-basic",...}` reads back `{"username":"u","type":"http-basic"}`; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `Route.properties.auth`, `RouteParams.properties.auth` and `WebhookTarget.properties.auth` each have the single key `oneOf` (five variants on `Route`), and none of the five `*AuthScheme` schemas declares a `type` property; a route posted with `"auth":{"type":"http-basic",...}` answers 201 and reads back `{"username":"u","type":"http-basic"}`. Identical to the committed capture.

**Repro:**

```bash
# Route.auth is an unconstrained oneOf:
jq '.components.schemas.Route.properties.auth' \
  packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json
# {
#   "oneOf": [
#     { "$ref": "#/components/schemas/HttpBasicAuthScheme" },
#     { "$ref": "#/components/schemas/ApiTokenAuthScheme" },
#     { "$ref": "#/components/schemas/ApiHeadersAuthScheme" },
#     { "$ref": "#/components/schemas/ApiQueryParamsAuthScheme" },
#     { "$ref": "#/components/schemas/OAuth2ClientCredentialsAuthScheme" }
#   ]
# }

# No `discriminator` block on the oneOf. And the individual schemas
# don't carry a `type` field either:
jq '.components.schemas.HttpBasicAuthScheme' \
  packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json
# {
#   "properties": {
#     "password": { "type": "string" },
#     "username": { "type": "string" }
#   },
#   "required": ["password", "username"],
#   "type": "object"
# }
# ^ no "type" property — but on the wire DHIS2 requires {"type": "http-basic", ...}.
```

**Expected:** Either

1. The `oneOf` carries a `discriminator` block:
   ```json
   "discriminator": {
     "propertyName": "type",
     "mapping": {
       "http-basic": "#/components/schemas/HttpBasicAuthScheme",
       "api-token":  "#/components/schemas/ApiTokenAuthScheme",
       "api-headers": "#/components/schemas/ApiHeadersAuthScheme",
       "api-query-params": "#/components/schemas/ApiQueryParamsAuthScheme",
       "oauth2-client-credentials": "#/components/schemas/OAuth2ClientCredentialsAuthScheme"
     }
   }
   ```
   And each referenced schema has `"type": { "type": "string", "enum": ["<tag>"] }` in its required properties.

2. Or, since the Java side uses Jackson's `@JsonTypeInfo(include = As.PROPERTY, property = "type")` + `@JsonSubTypes`, the OAS generator could project that directly into OpenAPI's discriminator syntax — the two are 1:1.

**Actual:** Neither. The `oneOf` is bare and the variant schemas drop the tag field.

**Impact:**

- Code generators (ours included) can't emit a typed tagged-union for `Route.auth`. Pydantic's `Field(discriminator="type")` can't be used because the variants don't declare a `Literal["<tag>"]` type field.
- Clients that construct a Route auth block from Python have no type-safe path to pick the right variant — you're down to dicts or `extra="allow"` carveouts.
- Reads work by accident (`extra="allow"` preserves the incoming `type` field) but writes are brittle: you have to remember to include `{"type": "..."}` manually on every payload.
- Blast radius is bigger than Route — this pattern repeats anywhere DHIS2 uses Jackson polymorphic subclasses (e.g. `AuthScheme` is referenced elsewhere; `AnalyticalObject` has similar shape).

**Current status:** patched locally in codegen. `packages/dhis2w-codegen/src/dhis2w_codegen/spec_patches.py::_patch_auth_scheme_discriminators` injects the discriminator block on `Route.auth`, `RouteParams.auth`, and `WebhookTarget.auth` before emission, and tags every `*AuthScheme` variant with its `type: Literal["<tag>"]` (plus restores `scopes` on `OAuth2ClientCredentialsAuthScheme`, which upstream also omits). Post-patch, the generated `Route.auth` is `Annotated[HttpBasicAuthScheme | ApiTokenAuthScheme | ... , Field(discriminator="type")] | None` and `RoutePayload.auth: AuthScheme | None` in the route plugin's service layer. The patch is idempotent — it short-circuits if DHIS2 ever lands a proper `discriminator` block upstream.

**Expected upstream fix:** DHIS2's springdoc/swagger generator should project the Jackson `@JsonTypeInfo` annotations into OpenAPI discriminator syntax:

```json
"Route": {
  "properties": {
    "auth": {
      "oneOf": [...],
      "discriminator": {
        "propertyName": "type",
        "mapping": {
          "http-basic": "#/components/schemas/HttpBasicAuthScheme",
          ...
        }
      }
    }
  }
}
```

And every `*AuthScheme` schema should declare a required `type` property with a single-value `enum` of its wire tag.

**How to know it's fixed:** `jq '.components.schemas.Route.properties.auth.discriminator' openapi.json` returns a non-null object after regeneration; every auth-scheme schema has a required `type` property with an `enum` of one value. At that point `spec_patches._patch_auth_scheme_discriminators` becomes a no-op and can be retired.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_14_live_verifier`

---

### 15. OAS emits `JobConfiguration.jobParameters` and `WebMessage.response` as undiscriminated `oneOf`s

**Observed on:** DHIS2 `2.42.4` (same OAS-gap family as #14).

**Status on v43 (2.43.1-SNAPSHOT, dev-2-43):** NOT fixed — `JobConfiguration.jobParameters` still emits as a bare `oneOf` (22 variants, dropped from 23 — membership is drifting slightly but discriminator still absent). `WebMessage.response` also unchanged (17 variants, no discriminator).

**Status on v41 (2.41.9-SNAPSHOT, dev-2-41):** NOT fixed, worse on the `WebMessage.response` side. `JobConfiguration.jobParameters` is unchanged (bare `oneOf`, no discriminator). `WebMessage.response` collapsed to a fully opaque `{"type": "object"}` — no `oneOf`, no variant list — so the OAS now communicates strictly less polymorphic info than v42/v43. Codegen still has to flatten to `dict[str, Any]`, and the hand-written `WebMessageResponse` typed accessors are still the only path consumers have to project the payload.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on `2.42.6` and `2.43.1`; half absent and half worse on `2.41.10`. `JobConfiguration.jobParameters` is a bare `oneOf` on every major — 22 variants on v43, 23 on v42 and 23 on v41, where `ImportOptions` is listed twice — with no `discriminator` anywhere. `WebMessage.response` is a 17-variant bare `oneOf` on v42 and v43 but is **not a `oneOf` at all** on `2.41.10`: it is the bare `{"type":"object"}`, so a generated client gets an untyped bag rather than an ambiguous union.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `JobConfiguration.jobParameters` is a bare `oneOf` of 22 and `WebMessage.response` a bare `oneOf` of 17, neither with a `discriminator`, the 2.43.1 counts.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `JobConfiguration.jobParameters` is a bare `oneOf` of 23 (22 unique, `ImportOptions` twice) and `WebMessage.response` a bare `oneOf` of 17, neither with a `discriminator`; the 2.42.6 counts, identical to the committed capture.

**Repro:**

```bash
# 23 variants, no discriminator:
jq '.components.schemas.JobConfiguration.properties.jobParameters' \
  packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print('variants:', len(d.get('oneOf',[]))); print('has discriminator:', 'discriminator' in d)"
# variants: 23
# has discriminator: False

# 17 variants, no discriminator:
jq '.components.schemas.WebMessage.properties.response' \
  packages/dhis2w-client/src/dhis2w_client/generated/v42/openapi.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); print('variants:', len(d.get('oneOf',[]))); print('has discriminator:', 'discriminator' in d)"
# variants: 17
# has discriminator: False
```

**Expected:** Both `oneOf`s carry a `discriminator` block identifying the Jackson type property. DHIS2's `JobParameters` hierarchy uses `@JsonTypeInfo(include = As.PROPERTY, property = "type")` server-side; `WebMessageResponse` has a similar polymorphic shape.

**Actual:** Bare `oneOf` on both. Same root cause as #14 (springdoc not projecting Jackson annotations).

**Impact:** Matches #14 — codegen can't emit typed tagged unions. Wider blast radius than `Route.auth` because these unions have 23 and 17 variants respectively, and the parent schemas are used heavily:

- `JobConfiguration` is the whole scheduler / async-task surface (`/api/jobConfigurations`).
- `WebMessage.response` is the body of every DHIS2 write that returns a detailed report (`ImportSummary`, `PredictionSummary`, `MergeWebResponse`, `ObjectReport`, ...).

**Workaround in this repo:**

- `WebMessage.response` is already flattened to `dict[str, Any]` via an explicit override in `_FIELD_OVERRIDES` (`packages/dhis2w-codegen/src/dhis2w_codegen/oas_emit.py`); the hand-written `dhis2w_client.v{41,42,43}.envelopes.WebMessageResponse` provides typed accessor methods (`.import_count()`, `.conflicts()`, ...) that project the field into useful shapes on demand.
- `JobConfiguration.jobParameters` doesn't have a workaround yet. The maintenance plugin uses `dict[str, Any]` for job-params input; a future `spec_patches.py` entry can tag these the same way #14 handled AuthScheme once the mapping from wire-tag to variant class is confirmed (DHIS2's `JobParametersSubtypes` enum + `@JsonSubTypes` is the ground truth).

**Expected upstream fix:** same as #14 — project Jackson annotations into OpenAPI discriminator syntax.

**How to know it's fixed:** run the same `jq` repro and see a non-null discriminator block; codegen then picks it up with zero repo changes.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_15_live_verifier`

---

### 28. OpenAPI `RelativePeriods` schema exposes 45 boolean fields instead of an enum

**DHIS2 version:** 2.42.4 (and likely every version since 2.40 — this is a codegen shape decision, not a runtime change)

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three and on every play channel: 45 boolean properties, no singular `RelativePeriod`. On `2.41.10` and `2.42.6` `MapView.relativePeriods` `$ref`s the same 45-flag bag alongside `Visualization` and `EventVisualization`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `RelativePeriods.properties` is 45 booleans, there is no `RelativePeriod` schema, and `Visualization`, `EventVisualization` and `MapView` all `$ref` the bag.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `RelativePeriods.properties` is 45 booleans, there is no `RelativePeriod` schema, and `Visualization`, `EventVisualization` and `MapView` all `$ref` the bag.

**Expected:** DHIS2 already models this internally as an enum:

[`RelativePeriodEnum.java`](https://github.com/dhis2/dhis2-core/blob/master/dhis-2/dhis-api/src/main/java/org/hisp/dhis/period/RelativePeriodEnum.java) — 45 canonical entries (`TODAY`, `LAST_12_MONTHS`, `THIS_YEAR`, …). The right OpenAPI shape is one of:

- `{"type": "string", "enum": ["TODAY", "LAST_12_MONTHS", ...]}` — single-window selection; matches the enum shape every other enum surfaces in the client.
- `{"type": "array", "items": {"type": "string", "enum": [...]}}` — multi-window selection. Closest to the real runtime semantics (a `Visualization` can pin multiple rolling windows at once).
- If the 45-flag ledger is genuinely required on the wire (because each flag is toggled independently by the UI), at minimum `additionalProperties: false` + a `discriminator` + a shared `enum` of valid property keys would let codegen detect typos and produce a typed API.

**Observed shape:**

```jsonc
// GET /api/openapi.json -> components.schemas.RelativePeriods
{
  "type": "object",
  "properties": {
    "biMonthsThisYear":   { "type": "boolean" },
    "last10FinancialYears": { "type": "boolean" },
    "last10Years":        { "type": "boolean" },
    "last12Months":       { "type": "boolean" },
    "last12Weeks":        { "type": "boolean" },
    // ...45 in total — see generated/v42/oas/relative_periods.py
    "yesterday":          { "type": "boolean" }
  }
}
```

Every rolling window is a SEPARATE top-level boolean property. Client codegen therefore emits 45 `bool | None = None` fields on a `RelativePeriods` pydantic / TypeScript / Java-generated model — one flag per window — with no discriminator, no `anyOf`, no `enum`, and no typed link to the upstream Java constant list.

**Actual impact:**
- Every generated client wraps `relativePeriods` as a BaseModel with 45 optional booleans. Callers have to `RelativePeriods(last12Months=True)` — the IDE can't offer completion, misspellings silently emit the wrong field, and there's no way to iterate "all valid relative periods" from the wire schema.
- Clients lose type-safety on a field that is in fact a discrete enum upstream.

**Workaround in this repo:**
Hand-written `RelativePeriod` StrEnum in `packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/periods.py` mirrors the 45 field names. `VisualizationSpec.relative_periods: frozenset[RelativePeriod]` lets callers select rolling windows from a closed set, then `to_visualization()` materialises the selection into a `RelativePeriods(**{p.value: True for p in ...})` block on the wire.

**Where:** `/api/openapi.json#/components/schemas/RelativePeriods` — the schema that renders on every Visualization / EventVisualization / Map via `relativePeriods`.

**Expected upstream fix:**
- `/api/openapi.json` exposes `RelativePeriodEnum.java` as `{"type": "string", "enum": [...]}` (or an `array` of the same), matching the Java-side enum shape.
- `Visualization.relativePeriods` / `EventVisualization.relativePeriods` / `Map.relativePeriods` typed as a list of that enum on the wire.

**How to know it's fixed:**
- `/api/openapi.json#/components/schemas` contains a `RelativePeriod` (singular) enum schema with 45 entries.
- `Visualization.relativePeriods` references `#/components/schemas/RelativePeriod` (either singular or as an array thereof) instead of the 45-field `RelativePeriods` bag.
- The hand-written `RelativePeriod` enum in this repo can be regenerated directly from OpenAPI and the workaround deleted.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_28_live_verifier`

---

### 42. `GET /api/systemSettings` returns `keyAnalysisDisplayProperty: "name"` (lowercase) — generated `SystemSettings` enum rejects it

**Observed on:** DHIS2 `2.42` + `2.43` (`https://play.im.dhis2.org/dev-2-42`, `.../dev-2-43`). Login as `admin/district`.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three on the wire (`'name'` lowercase against a `["NAME","SHORTNAME"]` enum), and the model half cannot exist on v41: the live `2.41.10` document carries 594 components and **no `SystemSettings`** — `/systemSettings/` `get` is typed as a free map `{"type":"object","additionalProperties":{"oneOf":[string,number,boolean]}}` — so nothing in the v41 tree can reject the value. The same mismatch lands one schema over there, on `UserSettings.analysisDisplayProperty`, emitted as `Literal["NAME","SHORTNAME"]` at `packages/dhis2w-client/src/dhis2w_client/generated/v41/oas/user_settings.py:17`. On `stable-2-41-10` the wire answered `'shortName'`, an instance setting rather than a release difference.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `/api/systemSettings` serves `keyAnalysisDisplayProperty: "name"` locally and on play `dev`, while the document types it as `$ref DisplayProperty` = `{"enum":["NAME","SHORTNAME"]}`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; `GET /api/systemSettings` returns `"name"`; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `GET /api/systemSettings` (and `/api/systemSettings/keyAnalysisDisplayProperty`) returns `"name"` while `SystemSettings.keyAnalysisDisplayProperty` is `$ref DisplayProperty` = `{"enum":["NAME","SHORTNAME"]}`; `dhis2w_client.generated.v42.oas.SystemSettings.model_validate` on the live response fails on that one key only.

**Repro (against any v42 / v43 instance):**

```bash
curl -sf -u admin:district 'https://play.im.dhis2.org/dev-2-42/api/systemSettings' \
  | python3 -c 'import sys,json; print(json.load(sys.stdin)["keyAnalysisDisplayProperty"])'
# -> name      (lowercase)
```

```python
# The generated OAS model can't validate the live response because of that one field:
from dhis2w_client.generated.v42.oas import SystemSettings

SystemSettings.model_validate(raw)  # raw = the JSON above
# pydantic ValidationError: keyAnalysisDisplayProperty
#   Input should be 'NAME' or 'SHORTNAME' [input_value='name']
```

**Expected:** `/api/systemSettings` returns `keyAnalysisDisplayProperty` in the same casing the OpenAPI `DisplayProperty` enum declares (`NAME` / `SHORTNAME`) — the same value the schema endpoint and most other resources use uppercase.

**Actual:** The settings endpoint serialises this enum lowercase (`name`), diverging from the OAS `DisplayProperty` enum. It is the **only** one of the ~100 settings keys that the generated `SystemSettings` rejects — every other key (including all the password/credential/registration/lockout fields) validates cleanly. So the full generated `SystemSettings` model can't parse a real `/api/systemSettings` response as-is.

**Impact:** Any caller wanting to read `/api/systemSettings` through the typed generated `SystemSettings`. One stray lowercase enum makes the whole-object parse fail.

**Workaround in this repo:** The [`dhis2w-security` pack](https://github.com/winterop-com/dhis2w-security)'s `SecuritySettings`
([`dhis2w_security/v43/models.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/models.py)) is a deliberate typed **projection** of the security-relevant fields of `SystemSettings` — it omits `keyAnalysisDisplayProperty`, so it validates the live response. This is the documented reason we don't reuse the generated `SystemSettings` wholesale for that read. When a typed full-settings accessor is wanted, the clean fix is an OAS spec-patch widening `DisplayProperty` (or that one field) to accept both casings, then `client.system.settings() -> SystemSettings`.

**How to know it's fixed:** `SystemSettings.model_validate(<live /api/systemSettings>)` succeeds without a spec-patch — i.e. DHIS2 ships `keyAnalysisDisplayProperty` uppercase.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_42_generated_system_settings_rejects_lowercase_display_property` (mocked) + `::test_bug_42_live_system_settings_lowercase_display_property` (live, `-m slow`).

---

### 49. v43 `DataValueFollowUpRequest.period` is typed as an object, but the wire accepts a string

**Observed on:** v43 generated OpenAPI (`dhis2w_client.generated.v43.oas`), 2026-06-24. v41/v42 type the same field as `str`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL with a changed layout: the live document still types `period` as an object, but inline (`{"type":"object","properties":{"id":{"type":"string","format":"period"}}}`) rather than through a named `DataValueFollowUpRequestPeriod` component; `dev-2-42` still says `{"type":"string","format":"period"}`. A verifier keyed on the component name would report a false fix.

**Status (2026-09-11):** v43-only. `2.42.6` and `2.41.10` both declare `{"type":"string","format":"period"}` and carry no `DataValueFollowUpRequestPeriod` component, so both are the correct side of the split; `2.43.1` still types the field as an inline object. A verifier keyed on the component name would read a false fix, since no such component exists on any major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `DataValueFollowUpRequest.properties.period` is the inline object `{"type":"object","properties":{"id":{"type":"string","format":"period"}}}`, with no `DataValueFollowUpRequestPeriod` component. `PUT /api/dataValues/followup` with `"period":"199001"` answers 200 and sets the flag, while the document's own shape `"period":{"id":"199001"}` answers `409 E2033 "Follow-up must be specified"` even with `"followup":true` in the body. Whether 2.43.1 refuses the object shape the same way was not checked (it needs a write).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, with a different refusal of the document's own shape. `"period":"199001"` answers 200 and sets the follow-up flag; `"period":{"id":"199001"}` now answers ``400 E8100 "Value #0 period not defined in group or value: `Input[... period=null ... followUp=true ...]`"``.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. The document types `period` as the inline object `{"type":"object","properties":{"id":{"type":"string","format":"period"}}}`. On a seeded value, `PUT /api/dataValues/followup` with `"period":"202501"` answers 200, and the document's own shape `"period":{"id":"202501"}` answers `409 E2033 "Follow-up must be specified"` with `"followup":true` in the body, as on 2.44 rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on 2.42.6. `DataValueFollowUpRequest.properties.period` is `{"type":"string","format":"period"}` live and in the capture, with no `DataValueFollowUpRequestPeriod` component; `PUT /api/dataValues/followup` with `"period":"202501"` answers 200, and the v43 object shape `{"id":"202501"}` answers `409 E2033 "Follow-up must be specified"` (with `"followup":false` in the body). The same v42 schema types `dataElement` as a data set UID (#155).

**Repro:** the `/api/dataValues/followup` PUT body schema in the v43 OpenAPI types `period` as `DataValueFollowUpRequestPeriod` (an object), whereas v41/v42 type it as a plain `string`:
```
# v43 openapi.json, components.schemas.DataValueFollowUpRequest.properties.period
#   -> {"$ref": "#/components/schemas/DataValueFollowUpRequestPeriod"}   (an object)
# v41/v42 -> {"type": "string"}
```
A live `PUT /api/dataValues/followup` with `{"dataElement":"...","period":"202403","orgUnit":"...","followup":true}` succeeds on all three majors (period is a plain ISO period string).

**Expected:** `period` typed as a `string` (an ISO period like `202403`), consistent with every other data-value endpoint and with v41/v42.

**Actual:** the v43 generated `DataValueFollowUpRequest(period="202403")` fails strict typing (`Argument "period" ... expected "DataValueFollowUpRequestPeriod | None"`), even though the string is what the server wants.

**Workaround in this repo:** `set_data_value_followup` builds the PUT body as a plain dict at the HTTP/JSON boundary instead of via the generated `DataValueFollowUpRequest` model, so the same code works across v41/v42/v43 (`packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/aggregate/service.py`).

**How to know it's fixed:** the v43 OpenAPI types `DataValueFollowUpRequest.period` as `string`, at which point the typed generated model can replace the hand-built body dict.

---

### 51. `ApiToken.expire` is optional in the OpenAPI document and required by `/api/schemas`, so the two introspection surfaces disagree on whether a non-expiring PAT is representable

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`); the schema half also on play `2.41.10` / `2.42.7` / `2.43.2`. Surfaced while building the security scanner's `tokens` check.

**Status per major (local stacks, 2026-09-07):** STILL on all three: the OpenAPI document lists `expire` as an optional `int64` on `ApiToken` while `/api/schemas/apiToken` marks it required, and a token posted without it is refused with 409.

**Status (2026-09-11):** STILL on all three and on every play channel: the document lists `expire` as an optional `int64` with `required: ["type"]` while `/api/schemas/apiToken` reports the same field `"required": true`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The document keeps `ApiToken.expire` an optional `int64` with `required: ["type"]`, while `/api/schemas/apiToken` reports it `{"required":true,"propertyType":"NUMBER"}`. A POST without `expire`, or with `"expire": null`, answers 201 and fills an expiry 30 days out, a PUT without `expire` answers ``409 E4000 "Missing required property `expire`"``, and `POST /api/metadata` with `apiTokens` is a silent `200` with `total: 0`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. The document keeps `expire` optional with `required: ["type"]` and `/api/schemas/apiToken` reports `{"required":true,"propertyType":"NUMBER"}`. A POST with `"expire": null` answers 201 and fills an expiry 30 days out, a PUT without `expire` answers 409 with ``E4000 "Missing required property `expire`"`` in its import report, and `POST /api/metadata` with `apiTokens` answers 200 with `total: 0`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The document keeps `ApiToken.expire` an optional `int64` with `required: ["type"]` and `/api/schemas/apiToken` reports `{"required":true,"propertyType":"NUMBER"}`. A POST with `"expire": null` answers 201 and fills an expiry 30 days out, a PUT without `expire` answers 409 with ``E4000 "Missing required property `expire`"`` in its object report, and `POST /api/metadata?importMode=VALIDATE` with `apiTokens` answers 200 with `total: 0` and no type reports, as on 2.43.2. The same POST drops a supplied `id` and `name` (#154).

**Repro:**

```bash
# The two introspection surfaces disagree about the same field.
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json?path=/api/apiToken' \
  | python3 -c "import sys,json;d=json.load(sys.stdin)['components']['schemas']['ApiToken'];print(d['properties']['expire'], d.get('required'))"
# -> {'type': 'integer', 'format': 'int64'}   ['type']        <- expire is OPTIONAL

curl -s -u admin:district 'http://localhost:8080/api/schemas/apiToken.json' \
  | python3 -c "import sys,json;print([p for p in json.load(sys.stdin)['properties'] if p['name']=='expire'])"
# -> [{'name': 'expire', 'propertyType': 'NUMBER', 'klass': 'java.lang.Long',
#      'required': True, 'writable': True, 'persisted': True}]   <- expire is REQUIRED

# Create fills the default; an explicit null is accepted and filled too.
curl -s -X POST http://localhost:8080/api/apiToken -H 'Content-Type: application/json' \
  -u admin:district -d '{"type":"PERSONAL_ACCESS_TOKEN_V2","expire":null}'
# -> 201; the read-back carries expire ~30 days out (DEFAULT_TOKEN_EXPIRE)

# Removing the expiry afterwards is refused.
FULL=$(curl -sg -u admin:district 'http://localhost:8080/api/apiToken/<UID>?fields=:owner')
BODY=$(echo "$FULL" | python3 -c "import sys,json;d=json.load(sys.stdin);d.pop('expire');print(json.dumps(d))")
curl -s -X PUT http://localhost:8080/api/apiToken/<UID> -H 'Content-Type: application/json' \
  -u admin:district -d "$BODY"
# -> 409 E4000 "Missing required property `expire`"

# And the metadata importer does not know the type at all.
curl -s -X POST http://localhost:8080/api/metadata -H 'Content-Type: application/json' -u admin:district \
  -d '{"apiTokens":[{"name":"x","type":"PERSONAL_ACCESS_TOKEN_V2","version":2,"key":"d2p_..."}]}'
# -> "stats": {"created": 0, ..., "total": 0}, "typeReports": []   <- silent no-op
```

**Expected:** the OpenAPI document and `/api/schemas` agree on whether `expire` is required, so a generator and a validating caller reach the same conclusion about whether a permanent credential exists in the model.

**Actual:** the OpenAPI document types `ApiToken.expire` as `{"type":"integer","format":"int64"}` with `required: ["type"]` only, so every generated tree emits `expire: int | None = None` (`generated/v{41,42,43}/oas/api_token.py`). `/api/schemas/apiToken` reports the same field `required: true`, and the update path enforces that with `409 E4000`. No API path reaches a null expire on 2.43.1: create fills the default even for an explicit `null`, a full-object PUT without the field is refused, and `POST /api/metadata` with an `apiTokens` collection is a silent no-op because `apiToken` is not an importable metadata type. A direct database insert is the only remaining route, and it is not exercisable over the API.

**Impact:** a generated client models a nullable expiry the server will not accept, and a caller trying to build the "permanent credential" the model permits gets a `409` with no hint that the OpenAPI document said otherwise. The tokens security check still cannot assume a live expiry — a `expire` already in the past is trivially reachable and is the same standing credential — but it must not rely on null being reachable to justify the finding.

**Workaround in this repo:** `evaluate_tokens` treats `expire_epoch_millis is None` (or an epoch already in the past) as non-expiring and raises a HIGH finding, defensively covering both. See [`dhis2w_security/core/tokens.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/tokens.py) and the per-tree `tokens_from_raw` in [`dhis2w_security/v43/_wire.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/_wire.py).

**How to know it's fixed:** `/api/openapi/openapi.json` lists `expire` in `ApiToken.required`, matching `/api/schemas/apiToken`, and the generated trees emit it non-optional.

**Verifier:** none yet.

---

### 52. No version-invariant generated OAuth2-client schema: v41 emits only the array-typed `OAuth2Client`, v42/v43 only the comma-string `Dhis2OAuth2Client`

**Observed on:** the generated OpenAPI trees for DHIS2 `2.41` / `2.42` / `2.43` (`dhis2w_client.generated.v{41,42,43}.oas`). Root cause is the v42 wire rename documented in DHIS2_ISSUES.md #39 (`cid` + arrays on v41 vs `clientId` + comma-strings on v42+).

**Status (2026-09-07):** unchanged in the regenerated trees (`2.41.9.1` emits the array-typed `OAuth2Client`, `2.42.6` and `2.43.1` the comma-string `Dhis2OAuth2Client`), and the runtime now agrees with the generated types: v42 and v43 store nothing for array-valued multi-valued fields (#117).

**Status (2026-09-11):** STILL on all three, with each major on its own side: `2.41.10` emits `OAuth2Client` keyed off `cid` with array-typed `grantTypes` and `redirectUris` and no `Dhis2OAuth2Client`; `2.42.6` and `2.43.1` emit `Dhis2OAuth2Client` with `clientId`, `authorizationGrantTypes` and `redirectUris` all typed `string`, and no `OAuth2Client`. No name and no type is shared, so no version-invariant generated model can exist.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Only `Dhis2OAuth2Client` exists; `clientId`, `authorizationGrantTypes`, `redirectUris`, `scopes` and `clientAuthenticationMethods` are all `{"type":"string"}` with no `required` list, matching the comma-joined strings `/api/oAuth2Clients` returns (`"authorization_code,refresh_token"`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Only `Dhis2OAuth2Client` exists (no `OAuth2Client`); `clientId`, `authorizationGrantTypes`, `redirectUris`, `scopes` and `clientAuthenticationMethods` are all `{"type":"string"}` with no `required` list, and `GET /api/oAuth2Clients` answers `{"pager":...,"oAuth2Clients":[...]}` with comma-joined strings (`"authorization_code,refresh_token"`), which the document declares as its 200 body.

**Repro (read the generated trees):**

```bash
# v41 has only the array-typed OAuth2Client (cid, grantTypes: list[str], redirectUris: list[str]):
grep -n "class OAuth2Client\b" packages/dhis2w-client/src/dhis2w_client/generated/v41/oas/o_auth2_client.py
ls packages/dhis2w-client/src/dhis2w_client/generated/v41/oas/dhis2_o_auth2_client.py  # absent

# v42/v43 have only the comma-string Dhis2OAuth2Client (clientId, authorizationGrantTypes: str, redirectUris: str):
grep -n "class Dhis2OAuth2Client\b" packages/dhis2w-client/src/dhis2w_client/generated/v42/oas/dhis2_o_auth2_client.py
ls packages/dhis2w-client/src/dhis2w_client/generated/v42/oas/o_auth2_client.py  # absent
```

**Expected:** one OAuth2-client schema usable across majors, or at least matching field types so a single reader can validate `/api/oAuth2Clients` on every version.

**Actual:** the v42 `cid` -> `clientId` rename plus the array -> comma-string field-type change (DHIS2_ISSUES.md #39) means each major emits a differently-named class with differently-typed multi-valued fields, and neither class exists in the other tree. There is no version-invariant generated OAuth2-client model: code that reads the client list must branch on version for the class name, the identifier field, and the grant/redirect field types. Only the list envelope key is common: `GET /api/oAuth2Clients` answers `{"pager": ..., "oAuth2Clients": [...]}` on 2.41.10, 2.42.7 and 2.43.2 alike, and each major's OpenAPI declares that same 200 body.

**Impact:** the auth-methods security check reads `/api/oAuth2Clients` on all three majors. The version-invariant reducer cannot consume the generated classes directly because they share neither a name nor a field shape.

**Workaround in this repo:** the auth-methods check defines a single hand-rolled version-invariant view-model `OAuth2ClientView` (`identifier`, `display_name`, `grant_types: frozenset[str]` normalised lowercase, `redirect_uris: tuple[str, ...]`; deliberately no secret field). Each per-tree `_wire.oauth2_clients` projects its own generated class into it off the shared `oAuth2Clients[]` envelope: v41 validates through `OAuth2Client` and reads `cid` + the array fields; v42/v43 validate through `Dhis2OAuth2Client`, read `clientId`, and split the comma-string grant/redirect fields into lists. v41 never imports `Dhis2OAuth2Client` and v42/v43 never import `OAuth2Client`. See [`dhis2w_security/core/auth_methods.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/auth_methods.py) and the per-tree `oauth2_clients` in [`dhis2w_security/v43/_wire.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/_wire.py).

**How to know it's fixed:** the generated trees emit one OAuth2-client schema (same class name, same identifier field, same multi-valued field types) across v41/v42/v43, at which point `OAuth2ClientView` and the per-tree `oauth2_clients` extractors collapse into one. Tied to DHIS2_ISSUES.md #39 being fixed upstream.

**Verifier:** none yet (covered by `packages/dhis2w-core/tests/security/test_auth_methods.py`, which exercises both wire shapes through the per-tree extractors).

---

### 80. `/api/completeDataSetRegistrations` has no component schema in the OpenAPI document

The paths are declared with an untyped request body; `components.schemas` carries only
`CompleteStatusDto` and `CompletenessMethod`. Nothing describes the registration row
itself, so codegen emits no model for the one payload the endpoint exists to accept.

**Observed on:** DHIS2 2.41 / 2.42 / 2.43 OpenAPI documents alike (2026-08-12).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: the one path `/api/completeDataSetRegistrations/` has `get`, `post` and `delete`, and `post.requestBody` is absent.

**Status (2026-09-11):** STILL on all three: `requestBody` is absent on `post` and no schema name contains `CompleteDataSetRegistration` on any major. `2.41.10` carries only `CompleteStatusDto` — not even the `CompletenessMethod` the entry names.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `#/paths/~1api~1completeDataSetRegistrations~1/post` carries no `requestBody`, and the only related schemas are `CompleteStatusDto`, `CompletenessMethod` and `DataSetCompletionDto`, as on 2.43.1.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `#/paths/~1api~1completeDataSetRegistrations~1` has `get`, `post` and `delete`, `post` carries no `requestBody`, and the only related schemas are `CompleteStatusDto`, `CompletenessMethod` and `DataSetCompletionDto`.

**Expected:** a component schema for the registration row (dataSet, period,
organisationUnit, attributeOptionCombo, date, storedBy, completed), as the sibling
data-value-set payloads have.

**Actual:** untyped request body on every major.

**Workaround in this repo:** hand-written `CompleteDataSetRegistration` /
`CompleteDataSetRegistrations` in `dhis2w_client/v4{1,2,3}/aggregate.py`, docstrings
citing this entry.

**Verifier:** none yet.

---

### 94. `/api/openapi/openapi.json` types the same `{id}` reference under two different component names on 2.43.x

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`) and play `2.43.2`; contrasted against play `2.41.10` / `2.42.7`.

Not a wire defect. `/api/schemas` declares both sides of the `ProgramRule` reference pair
symmetrically on every major, and both arrive as `{"id": ...}` — the DIVERGENCE a reader
meets in the generated models is this repo's codegen, recorded in the impact line below.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: the same `{id}` reference is typed under two component names in the OpenAPI document; the wire carries `{"id": ...}` on both sides.

**Status (2026-09-11):** v43-only. `2.42.6` `$ref`s `BaseIdentifiableObject` on both sides of `ProgramRule` for the same wire shape, and `2.41.10` uses **neither** named component — both sides are inline anonymous `{id}` objects — so both agree with each other and with the wire, at the cost of being unnamed on v41.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `ProgramRule.program` is `$ref IdentifiableObject` and `programRuleActions.items` is `$ref BaseIdentifiableObject`; the two components differ (`BaseIdentifiableObject` adds `displayName` and `href`), while the wire carries `{"program":{"id":"IpHINAT79UW"},"programRuleActions":[{"id":"v434s5YPDcP"}]}`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on 2.42.6. `ProgramRule.program` is `$ref BaseIdentifiableObject` and `programRuleActions.items` is `$ref BaseIdentifiableObject`, live, in the capture and on play `stable-2-42-7`, matching the wire `{"program":{"id":"IpHINAT79UW"},"programRuleActions":[{"id":"v434s5YPDcP"}]}`.

**Repro:**

```bash
# The wire: both references are the same {id} object.
curl -s -u admin:district -g \
  "http://localhost:8080/api/programRules?fields=id,program[id],programRuleActions[programRuleActionType,dataElement[id]]&paging=false" \
  | head -c 300
# -> {"programRules":[{"program":{"id":"IpHINAT79UW"},
#     "programRuleActions":[{"programRuleActionType":"SHOWWARNING","dataElement":{"id":"H6uSAMO5WLD"}}], ...

# /api/schemas types both sides, on every major:
curl -s -u admin:district 'http://localhost:8080/api/schemas/programRule.json' | python3 -c "
import sys, json
for p in json.load(sys.stdin)['properties']:
    if p['name'] in ('program', 'programRuleAction'):
        print({k: p.get(k) for k in ('name','propertyType','itemPropertyType','klass','itemKlass')})
"
# {'name':'program','propertyType':'REFERENCE','klass':'org.hisp.dhis.program.Program'}
# {'name':'programRuleAction','propertyType':'COLLECTION','itemPropertyType':'REFERENCE',
#  'itemKlass':'org.hisp.dhis.programrule.ProgramRuleAction'}

# The OpenAPI document names the two the same shape under two component names on 2.43.x:
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json?path=/api/programs' | python3 -c "
import sys, json
q = json.load(sys.stdin)['components']['schemas']['ProgramRule']['properties']
print(json.dumps(q['program'])); print(json.dumps(q['programRuleActions']))"
# 2.43.x: {"$ref": ".../IdentifiableObject"}  /  {"type":"array","items":{"$ref":".../BaseIdentifiableObject"}}
# 2.42.7: both sides BaseIdentifiableObject
# 2.41.10: both sides inlined as the identical {id} object
```

**Expected:** one component name for one wire shape, so a generator emits one class for a
reference wherever it appears.

**Actual:** on 2.43.x the singular reference resolves to `IdentifiableObject` and the
collection item to `BaseIdentifiableObject`. Both resolve to the same `{"id": ...}` wire
object, and 2.42.7 uses `BaseIdentifiableObject` for both, so the split is 2.43-only and
cosmetic on the wire. `/api/schemas` gives a generator everything it needs to type both sides
identically: `propertyType: REFERENCE` with a `klass` on the singular, `itemPropertyType:
REFERENCE` with a concrete `itemKlass` on the collection.

**Impact:** the divergence a caller actually meets is local, not upstream. `dhis2w-codegen`
maps `propertyType: REFERENCE` to `Reference` but drops `itemPropertyType: REFERENCE` on a
COLLECTION to `list[Any]`, so all three committed trees emit `program: Reference | None`
beside `programRuleActions: list[Any] | None`
(`packages/dhis2w-client/src/dhis2w_client/generated/v4{1,2,3}/schemas/program_rule.py`). A
reader written against one shape silently yields None against the other, and the failure is
invisible: every rule is skipped and the run reports no rules rather than an error. Teaching
the emitter to consume `itemPropertyType` / `itemKlass` closes it without any upstream change.

**Workaround in the dhis2w-fhir pack:** `_referenced_uid` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py) reads both shapes, so each call site names
the DHIS2 fact rather than the wire encoding it happened to arrive in.

**How to know it's fixed:** the 2.43.x OpenAPI document names one component for both
references, matching 2.42.7.

---

### 95. `categoryOption.aggregationType` is schema-typed BOOLEAN on 2.43.1 while every sibling says CONSTANT

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`). Already fixed on
`2.43.2-SNAPSHOT` (`play.im.dhis2.org/dev-2-43`).

**Status (2026-09-07):** depends on the instance's state, not only on the release. A `dhis2/core:2.43.1.0` booted on an empty, Flyway-bootstrapped database (what `make dhis2-codegen-all VERSIONS=v43` sees) reports `aggregationType` as `BOOLEAN`, and today's regen against that image reproduced the committed `generated/v43` tree byte for byte. The same release with the Sierra Leone seed loaded (local stack) and `play.im.dhis2.org/stable-2-43-1` (same revision `9cbfbf3`) report `CONSTANT` with the full 21-value list, matching `dataElement`. `dev-2-43` (`2.43.2-SNAPSHOT`) reports `CONSTANT` on an empty and a seeded database alike.

**Status (2026-09-11):** state-dependent rather than release-dependent, which the entry should say. Every reachable `2.43.1` — the local stack, `stable-2-43-1` and `dev-2-43` — reports `categoryOption.aggregationType` as `CONSTANT` with 21 constants, identical to `dataElement` and to what `2.42.6` and `2.41.10` report, and the document `$ref`s `AggregationType`. The `BOOLEAN` reading belongs to `dhis2/core:2.43.1.0` on an empty Flyway-bootstrapped database, which is what codegen sees and what the committed `generated/v43/schemas/category_option.py` (`aggregationType: bool | None`) records. `dev-2-43` reporting `CONSTANT` is the tripwire for when the v43 pin moves; a verifier for this entry has to key off the committed tree, not off a live instance.

**Status (2026-09-30):** boot-dependent, not state-dependent. Three fresh boots of `dhis2/core:2.43.1.0` on the same empty database answered `CONSTANT`, `CONSTANT`, `BOOLEAN`, and the OpenAPI document moved with it (`$ref AggregationType` twice, `boolean` once), so the earlier empty-versus-seeded split was two draws of the same coin. Entry #133 carries the mechanism. The generated v43 model now types the field as `AggregationType` on every capture: `packages/dhis2w-codegen/src/dhis2w_codegen/schema_patches.py` pins it to `dataElement.aggregationType` on the same server, and the committed `schemas_manifest.json` keeps what the server reported.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** INCONCLUSIVE: the flip did not reproduce, and five draws cannot rule out a low-rate one. On five 2.44 boots (the one the sweep ran on and four sampled for codegen) and on play `dev`, `CategoryOption.aggregationType` and `CategoryOptionParams.aggregationType` are `$ref AggregationType`, and `/api/schemas/categoryOption` reports `CONSTANT` with 21 constants. `GET /api/categoryOptions?fields=id,aggregationType` omits the property on every category option (24 locally, 86 on play `dev`), as it does on `2.42.6` and `2.43.1`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** INCONCLUSIVE. Both pointers read `$ref: AggregationType` on a sixth boot, and `/api/schemas/categoryOption` says `CONSTANT`; reads omit `aggregationType` on every category option.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. Two of four fresh boots of `dhis2/core:2.43.2.0` on an empty database typed `CategoryOption.aggregationType` (and `CategoryOptionParams.aggregationType`) as `{"type":"boolean"}`, the other two as `$ref: AggregationType`, and the boot that built the seed dump reported `propertyType: BOOLEAN` on `/api/schemas/categoryOption`. `GET /api/categoryOptions?fields=id,aggregationType` omits the property on every category option.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE. On this boot, in the committed capture and on play `stable-2-42-7`, `CategoryOption.aggregationType` and `CategoryOptionParams.aggregationType` are `$ref AggregationType`, and `/api/schemas/categoryOption` reports `CONSTANT` (`org.hisp.dhis.analytics.AggregationType`, 21 constants); the three 2.42.7 stability boots in #133 did not move this pointer. `GET /api/categoryOptions?fields=id,aggregationType` omits the property on all 18 category options.

**Repro:**

```bash
curl -s -u admin:district \
  "http://localhost:8080/api/schemas/categoryOption.json?fields=properties[name,propertyType,constants]" \
  | jq '.properties[] | select(.name=="aggregationType")'
# -> {"propertyType": "BOOLEAN", "name": "aggregationType"}

curl -s -u admin:district \
  "http://localhost:8080/api/schemas/dataElement.json?fields=properties[name,propertyType]" \
  | jq '.properties[] | select(.name=="aggregationType")'
# -> {"propertyType": "CONSTANT", "name": "aggregationType"}
```

**Expected:** `aggregationType` is the `AggregationType` enum on every schema that carries
it, as `dataElement` reports on the same instance and as `categoryOption` itself reports on
v41, v42, and 2.43.2-SNAPSHOT (`CONSTANT` with the twenty-one aggregation constants).

**Actual:** the 2.43.1 release's schema introspection types `categoryOption.aggregationType`
as `BOOLEAN`, so anything generated from `/api/schemas` types the field as a boolean on this
one resource of this one release.

**Impact:** a model generated from a boolean boot carries `aggregationType: bool | None` where
the v41 and v42 trees carry the enum. The property is absent from reads: `GET
/api/categoryOptions?fields=id,aggregationType` omits it on every category option on `2.42.6`,
`2.43.1` and 2.44 (play `stable-2-42-6`, `stable-2-43-1`, `dev`). What moves between boots is its
declared type, which is the `AggregationType` enum on v41, v42 and most 2.43.1 boots.

**Workaround in this repo:** `packages/dhis2w-codegen/src/dhis2w_codegen/schema_patches.py` pins
`categoryOption.aggregationType` to the type `dataElement.aggregationType` reports on the same
server before emission, so the generated v43 model carries the enum whichever boot the capture
read. The committed `schemas_manifest.json` keeps the raw reading.

---

### 100. The OpenAPI document routes `PUT /api/<type>/{uid}/sharing` for 23 types whose schema says `shareable: false`, and the refusal blames data sharing

`/api/schemas/<type>` carries a `shareable` flag that says whether a type has sharing at all,
and `GET /api/sharing?type=<type>` refuses the non-shareable ones outright. The OpenAPI document
does not agree with either: it emits a `PUT /api/<type>/{uid}/sharing` operation, declaring a
`204` success, for 23 types whose schema says `shareable: false`. The route is live — it reaches
the sharing importer rather than 404ing — and refuses every payload with `E3016 "Data sharing is
not enabled for this object"`, including a payload that asks for no data access whatsoever. So
the one error a caller can get names the wrong reason: the object has no *metadata* sharing
either, and the message speaks only about data sharing.

**Observed on:** DHIS2 `2.43.1`, revision `9cbfbf3` (local `dhis2/core` stack, `admin:district`).

**Status (2026-09-07):** STILL on `2.43.1.0` (local) and on the v43 channels (79 routed, 23 `shareable: false`); the v41 and v42 channels count 80 and 24, the difference being `pushAnalysis`.

**Status (2026-09-11):** STILL on all three. The counts are 80 routed `{uid}/sharing` writes with 24 `shareable: false` on `2.41.10` and `2.42.6` — the entry's 23 names plus `pushAnalysis` — and 79 with 23 on `2.43.1`, the majors differing by the withdrawn `mapViews` routes rather than by anything about sharing. The refusal is unchanged everywhere: `GET /api/sharing?type=organisationUnit` answers `409 "Type organisationUnit is not supported."` and the routed `PUT` answers `409 E3016 "Data sharing is not enabled for this object"`. One addition: five of the routed plurals (`apiTokens`, `dimensions`, `identifiableObjects`, `messages`, `sms`) have no `/api/schemas` entry at all, so for those there is not even a `shareable` flag to check the route against.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. There are 79 routed `PUT /api/<type>/{uid}/sharing` operations, 23 of them for `shareable: false` types (the same 23 names as on 2.43.1). `GET /api/sharing?type=organisationUnit` answers `409 "Type organisationUnit is not supported."` and the routed PUT answers `409 E3016 "Data sharing is not enabled for this object"` for both `--------` and `r-------`. `apiTokens`, `dimensions`, `identifiableObjects`, `messages` and `sms` are still routed with no `/api/schemas` entry.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. 78 `PUT /api/<plural>/{uid}/sharing` routes, 23 of them for types whose schema says `shareable: false`; there is no `sms` sharing route, so four routed plurals have no `/api/schemas` entry. `/api/sharing?type=organisationUnit` answers `409 "Type organisationUnit is not supported."` and the routed PUT `409 E3016`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; the routed `PUT` on `organisationUnits/ImspTQPwCqd/sharing` answers 409 with `E3016 "Data sharing is not enabled for this object"` inside its import report, and 23 of the 79 routed types say `shareable: false`; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, the 2.42.6 counts. 80 routed `PUT /api/<plural>/{uid}/sharing` operations, 24 of them for `shareable: false` types (the 23 names plus `pushAnalysis`), and `apiTokens`, `dimensions`, `identifiableObjects`, `messages` and `sms` are routed with no `/api/schemas` entry. `GET /api/sharing?type=organisationUnit` answers `409 "Type organisationUnit is not supported."` and the routed PUT on `organisationUnits/ImspTQPwCqd/sharing` answers 409 with `E3016 "Data sharing is not enabled for this object"` for both `--------` and `r-------`.

**Repro** (the write leg is refused, so nothing is persisted; run against any existing
organisation unit UID — `ImspTQPwCqd` is the Sierra Leone root in the demo seed):

```bash
# Leg 1 — the OpenAPI document routes the operation and declares a 204.
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json' \
  | python3 -c "import sys,json;p=json.load(sys.stdin)['paths']['/api/organisationUnits/{uid}/sharing'];print(sorted(p),p['put']['operationId'],sorted(p['put']['responses']))"
# -> ['put'] OrganisationUnit.setSharing ['204', '403', '404']

# Leg 2 — the schema says the type has no sharing.
curl -s -u admin:district 'http://localhost:8080/api/schemas/organisationUnit?fields=name,shareable'
# -> {"name":"organisationUnit","shareable":false}

# Leg 3 — the sharing API refuses the type by name, with 409 rather than 404.
curl -s -u admin:district 'http://localhost:8080/api/sharing?type=organisationUnit&id=ImspTQPwCqd'
# -> HTTP 409 {"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR",
#     "message":"Type organisationUnit is not supported."}

# Leg 4 — the routed PUT reaches the sharing importer and refuses with a data-sharing message,
#         even for a payload that grants no data access at all.
curl -s -u admin:district -X PUT -H 'Content-Type: application/json' \
  -d '{"object":{"publicAccess":"--------"}}' \
  'http://localhost:8080/api/organisationUnits/ImspTQPwCqd/sharing'
# -> HTTP 409 {"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR",
#     "message":"One or more errors occurred, please see full details in import report.",
#     "response":{"status":"ERROR","stats":{"created":0,"updated":0,"deleted":0,"ignored":0,"total":0},
#      "objectReports":[{"klass":"org.hisp.dhis.user.sharing.Sharing","index":0,
#       "errorReports":[{"message":"Data sharing is not enabled for this object","errorCode":"E3016",
#        "mainKlass":"org.hisp.dhis.user.sharing.Sharing",
#        "errorKlass":"org.hisp.dhis.organisationunit.OrganisationUnit"}]}]}}
# Identical for publicAccess "r-------", "rw------" and "rwrw----": the access string is not
# what the refusal turns on.

# Leg 5 — the scale of the mismatch: how many routed sharing PUTs belong to non-shareable types.
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json' -o /tmp/oas.json
curl -s -u admin:district 'http://localhost:8080/api/schemas?fields=plural,shareable' -o /tmp/schemas.json
python3 -c "
import json,re
routes={re.match(r'/api/(\w+)/',p).group(1) for p,v in json.load(open('/tmp/oas.json'))['paths'].items() if p.endswith('/{uid}/sharing') and 'put' in v}
byplural={s['plural']:s for s in json.load(open('/tmp/schemas.json'))['schemas'] if 'plural' in s}
bad=sorted(p for p in routes if p in byplural and not byplural[p].get('shareable'))
print(len(routes),'routed;',len(bad),'non-shareable:',bad)"
# -> 79 routed; 23 non-shareable: ['analyticsTableHooks', 'categoryOptionCombos', 'dashboardItems',
#    'dataEntryForms', 'dataSetNotificationTemplates', 'indicatorTypes', 'jobConfigurations',
#    'messageConversations', 'oAuth2Clients', 'options', 'organisationUnitLevels',
#    'organisationUnits', 'predictors', 'programNotificationTemplates', 'programRuleActions',
#    'programRuleVariables', 'programRules', 'programSections', 'programStageSections',
#    'sections', 'smsCommands', 'users', 'validationNotificationTemplates']
```

`indicatorTypes` behaves identically to `organisationUnits` on legs 3 and 4, so this is the
class-wide shape rather than an organisation-unit special case.

**Expected:** the OpenAPI document does not declare a sharing write for a type whose schema says
the type has no sharing. Failing that, the refusal names the actual reason — the type is not
shareable — rather than attributing it to data sharing, and the two introspection surfaces
(`/api/schemas`'s `shareable` and the OpenAPI path list) agree on which types are writable.

**Actual:** 23 of the 79 declared `{uid}/sharing` write routes address types the schema marks
`shareable: false`. All of them are live and all of them fail, with `E3016` naming data sharing
whatever access string the payload asks for. A generated client that trusts the OpenAPI document
emits 23 methods that cannot succeed, and the error text sends whoever calls one of them looking
for a data-sharing toggle that does not exist. `/api/sharing?type=` answering `409` rather than
`404` for these types is the same disagreement seen from the read side (see #101 and
docs/api/sharing.md).

**Impact:** anything generated from the OpenAPI document, and anyone reading `E3016` at face
value. Sharing an organisation unit is a thing people reasonably try — organisation-unit
visibility is scoped by the user's capture and search trees, not by a sharing block, and neither
the OpenAPI document nor the error message says so.

**Workaround in this repo:** the sharing helpers go through `/api/sharing?type=`, which refuses
non-shareable types by name up front, rather than through the per-type `{uid}/sharing` route
(`packages/dhis2w-client/src/dhis2w_client/v43/sharing.py`). The refusal shape is documented at
`docs/api/sharing.md`.

**How to know it's fixed:** the count in leg 5 reaches zero, or leg 4 answers an error whose
message names non-shareability rather than data sharing.

**Verifier:** none yet.

---

### 122. The OpenAPI document's `info.version` reads `2.42` on a 2.43.1 server

`GET /api/openapi/openapi.json` on `2.43.1` declares `"info":{"version":"2.42"}`
— the same string a `2.42.6` server emits. So the document cannot be used to
tell the two majors apart, and a consumer that keys on `info.version` silently
treats a v43 document as a v42 one. `2.41.10` is the only one of the three that
labels itself correctly.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stack; with `2.42.6.0` (rev
`dd8bdbb`) and `2.41.10.0` (rev `1a3484f`) as the comparison. The committed v43 snapshot says
`2.42` as well, so this is not a live-versus-snapshot artefact.

**Status (2026-09-11):** new, from the v43 OpenAPI audit and confirmed from the other side by the v42 one — the two servers emit the identical string. v43-only in the sense that v42's value is correct; v41 emits `2.41`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, two majors wide now. `/api/openapi/openapi.json` declares `"info":{"version":"2.42"}` on a server whose `/api/system/info` says `2.44-SNAPSHOT` rev `b732899`, locally and on play `dev` alike; `info` carries only `title`, `version`, `license` and `contact`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `info.version` is `2.42` on a server whose `/api/system/info` says `2.43.2` rev `13927ae`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on 2.42.6: `info.version` is `2.42` on a server whose `/api/system/info` says `2.42.7` rev `633b694`, the right major; `info` carries `title`, `version`, `license` and `contact` and still no patch level, locally and on play `stable-2-42-7`.

**Repro:**

```bash
for host in v43 v42 v41; do :; done   # one local stack at a time
curl -su admin:district localhost:8080/api/openapi/openapi.json | jq -c '.info'
# 2.43.1  -> {"title":"DHIS2 API","version":"2.42"}
# 2.42.6  -> {"title":"DHIS2 API","version":"2.42"}
# 2.41.10 -> {"title":"DHIS2 API","version":"2.41"}
curl -su admin:district localhost:8080/api/system/info | jq -c '{version,revision}'
# 2.43.1  -> {"version":"2.43.1","revision":"9cbfbf3"}
```

**Expected:** `info.version` names the major the server runs, and ideally the patch level too, so a
consumer holding only the document knows what it is holding.

**Actual:** `2.42` on a 2.43.1 server. No `info` carries a patch level on any major, so
`/api/system/info` is the only reliable version source — which a consumer reading a saved document
does not have.

**Impact:** codegen, schema-diff tooling and any archive of captured documents cannot identify a
document by its own contents. Two documents that differ in 1780 paths and 925 schemas carry the
same version string.

**Workaround in this repo:** `packages/dhis2w-client/src/dhis2w_client/generated/v{41,42,43}/openapi_manifest.json`
carries a `raw_version` recorded from `/api/system/info` at capture time, because the document's own
`info.version` cannot be trusted to identify it.

**How to know it's fixed:** a `2.43.x` server emits `"version":"2.43"` (or the full patch level).

---

### 123. The v41 OpenAPI document keeps `/api` in `servers[0].url` and spells every path key unprefixed, and `?path=` is either ignored or silently empty

`2.41.10` puts the `/api` prefix in the document's server URL, so its path keys
read `/dataValues/`, `/tracker/events/`, `/organisationUnits/{uid}/sharing`.
`2.42.6` and `2.43.1` moved the prefix into the path keys and left `servers` at
the bare origin. Any tool that carries one JSON pointer across majors misses on
v41. The document's own `path` filter makes that worse rather than better: given
the v42-style prefix it answers a **well-formed empty document** with no
diagnostic, and given the correct prefix it ignores the filter and returns
everything.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), with `2.42.6.0` (rev `dd8bdbb`) and
`2.43.1.0` (rev `9cbfbf3`) as the contrast cases. All three local stacks, `admin:district`.

**Status (2026-09-11):** new, from the v41 OpenAPI audit and the v41 and v42 metadata batches. The prefix split is v41-versus-v42/v43; the ignored filter reproduces on `2.41.10` and `2.42.6` alike, and the silently empty answer for the wrong prefix is a v41 observation because v41 is the only major whose keys lack the prefix.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT APPLICABLE. 2.44 keeps the v42/v43 layout: `servers[0].url` is `http://localhost:8080/` and every path key carries `/api`. `?path=/api/routes`, `?path=/routes` and `?path=/api/messageConversations` are all ignored and return the whole document (1790 paths, 933 schemas, 7 010 987 bytes) with `200`, which is the v42 behaviour; no silently empty answer was seen.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT APPLICABLE, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL: the v41 prefix half does not apply (`servers[0].url` is `http://localhost:8080/` and every path key but `/` carries `/api`), and the ignored filter reproduces. `?path=/api/routes`, `?path=/routes`, `?path=/api/messageConversations` and `?path=/nothingHere` all answer 200 with the whole document (1775 paths, 931 schemas, 7 210 887 bytes); play `stable-2-42-7` ignores `?path=/api/routes` the same way.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, as on 2.42.7. The prefix half does not apply, as on 2.44: `servers[0].url` is `http://localhost:8080/` (play: `http://play.im.dhis2.org/stable-2-43-2/`) and every path key carries `/api`. The filter half holds as on v42: `?path=/api/routes`, `?path=/routes` and `?path=/api/messageConversations` are all ignored and return the whole document (1781 paths, 926 schemas, 6 943 119 bytes, `200`), with no silently empty answer. The operation's six parameters are `$ref`s to `OpenApiGenerationParams.*` and `OpenApiScopingParams.scope`, so `path` is not a declared parameter at all, and the per-path route `/api/routes/openapi.json` does filter (18 paths).

**Repro:**

```bash
U=http://localhost:8080

curl -su admin:district "$U/api/openapi/openapi.json" | jq -c '.servers, (.paths|keys|.[0:3])'
# 2.41.10 -> [{"url":"http://localhost:8080/api"}]
#            ["/32/tracker/trackedEntities/{uid}","/access","/access/{type}/{uid}"]
# 2.42.6 / 2.43.1 -> [{"url":"http://localhost:8080/"}]
#            ["/api/access", ...]

# The `path` filter, wrong prefix — 200, well-formed, empty, no diagnostic:
curl -su admin:district "$U/api/openapi/openapi.json?path=/api/routes" | wc -c
# 2.41.10 -> 891           (no `paths`, no `components`)

# The `path` filter, right prefix — ignored, whole document:
curl -su admin:district "$U/api/openapi/openapi.json?path=/routes" | jq '.paths|length'
# 2.41.10 -> 1902          (the whole document)
curl -su admin:district "$U/api/openapi/openapi.json?path=/api/messageConversations" | jq '.paths|length'
# 2.42.6 -> 1775, 2.41.10 -> 1902    (the filter is ignored on both)
```

**Expected:** one path-key spelling across majors, or at least a document whose `path` filter
either filters or refuses. An empty document answered with 200 is the worst of the three outcomes.

**Actual:** the prefix moved between `2.41` and `2.42` with no signal in the document itself, and
the `path` filter is a no-op for a prefix the document knows and a silent empty answer for one it
does not.

**Impact:** cross-major tooling — codegen, a client that resolves an operation by pointer, a
maintainer pasting a v42 pointer at a v41 document — reads a well-formed OpenAPI document with
nothing in it and no error to catch. That is indistinguishable from "this server exposes no
routes".

**Workaround in this repo:** `packages/dhis2w-codegen` reads whole documents and never uses the
`path` filter; every pointer in this file is written in its own major's spelling.

**How to know it's fixed:** `?path=` returns only the matching paths (or a `400` for a prefix that
matches nothing) on every major, and the path-key spelling is the same across majors.

---

### 133. One image builds a different OpenAPI document and `/api/schemas` on each boot: colliding members resolve in no fixed order

DHIS2 builds `/api/openapi/openapi.json` and `/api/schemas` at startup. Where two Java members
map to the same property name, the one that wins is not fixed: three fresh boots of the same
`dhis2/core:2.43.1.0` image on the same empty database answered with two different types for
`categoryOption.aggregationType`, and both surfaces moved together. `2.42.6.0` does the same for
`Page.items`, and on every major some path parameters change type between boots.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`) and `dhis2/core:2.42.6.0` (rev `dd8bdbb`),
local stack on an empty Flyway-bootstrapped database (`infra/scripts/openapi_stability.sh`), plus
`play.im.dhis2.org/stable-2-43-1` and `stable-2-42-6`. `dhis2/core:2.41.10.0` (rev `1a3484f`): five
captures agree on every component; only path parameters move.

**Status (2026-09-30):** new. Sampled on 2026-09-30: four local boots and one play capture of
`2.43.1`, four local boots and one play capture of `2.42.6`, four local boots and one play capture
of `2.41.10`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. This boot's document differs from the committed capture of another 2.44 boot in the operationId of `POST /api/dataSets/{uid}/form` and in the `oneOf` order of the `200` responses of `/api/files/script`, `/api/files/style` and `/api/files/style/external`; `Instant/oneOf` and the `required` lists of `RelationshipItemParams`, `TrackedEntityParams` and `TrackerEventParams` happen to coincide with the capture. On this boot `programStatus` on 16 `/api/analytics/trackedEntities/{query,aggregate}/{trackedEntityType}*` routes is the boolean-with-array-default `{"type":"boolean","default":[]}` (while `headers` is a string array), and the server takes `programStatus=IpHINAT79UW.ACTIVE` (200) and refuses `programStatus=true` with `400 "Specified program true does not exist"`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. Five boots of `c48aedc` (four fresh, one audited) moved `Instant/oneOf` order, `required` on `MetadataExportParams` and `TrackerEventParams`, the operationId of `POST /api/dataSets/{uid}/form`, the `oneOf` order of the `/api/files/script`, `/api/files/style` and `/api/files/style/external` responses, and `enrollmentStatus` on the 16 `analytics/trackedEntities/{query,aggregate}` routes (see the OpenAPI document section).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Three fresh boots of `dhis2/core:2.42.7.0` on an empty database (`infra/scripts/openapi_stability.sh`) disagree on 7 pointers: `Page.items` (`EntityType`, `TrackerEnrollment`, `TrackerRelationship`) with the `EntityType` placeholder component, `Instant/oneOf` order, the operationId of `GET /api/dataValueSets/`, and the `oneOf` order of the `200` responses of `/api/files/script`, `/api/files/style` and `/api/files/style/external`. Every boot, and the codegen capture, types `ImportConflicts.conflicts` as `boolean` where play's `stable-2-42-7` documents the array (#148).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL, on fewer pointers. Four fresh boots of `dhis2/core:2.43.2.0` on an empty database (`infra/scripts/openapi_stability.sh` plus the codegen capture) disagree on 11 pointers: `CategoryOption.aggregationType` and `CategoryOptionParams.aggregationType` with their `required` lists, `Instant/oneOf` order, the operationId of `POST /api/dataSets/{uid}/form`, and the `oneOf` order of the `200` responses of `/api/files/script`, `/api/files/style` and `/api/files/style/external`. The `required` lists of `ObjectReport`, `TypeReport`, `Grid` and `MetadataExportParams` and the `outlierDetection` and `trackedEntities/query` parameters agree on all four. `programStatus` and the new `enrollmentStatus` on `/api/analytics/trackedEntities/query/{trackedEntityType}` are the boolean-with-array-default `{"type":"boolean","default":[]}` on every boot. The pinned codegen emits the same tree from all four captures.

**Repro:**

```bash
# Boot the same image several times (fresh container, same empty database each time) and run:
curl -gsu admin:district "localhost:8080/api/schemas/categoryOption.json?fields=properties[name,propertyType,klass]" \
  | jq -c '.properties[] | select(.name=="aggregationType")'
curl -su admin:district localhost:8080/api/openapi/openapi.json \
  | jq -c '.components.schemas.CategoryOption.properties.aggregationType'
# 2.43.1, boot 1 -> {"klass":"org.hisp.dhis.analytics.AggregationType","propertyType":"CONSTANT",...}
#                   {"$ref":"#/components/schemas/AggregationType"}
# 2.43.1, boot 2 -> the same
# 2.43.1, boot 3 -> {"klass":"java.lang.Boolean","propertyType":"BOOLEAN",...}
#                   {"type":"boolean"}

curl -su admin:district localhost:8080/api/openapi/openapi.json | jq -c '.components.schemas.Page.properties.items'
# 2.42.6 across five captures -> items of TrackerRelationship, TrackerTrackedEntity, TrackerEnrollment, EntityType

curl -su admin:district localhost:8080/api/openapi/openapi.json \
  | jq -c '.paths["/api/analytics/outlierDetection"].get.parameters[] | select(.name=="headers") | .schema'
# 2.43.1, one boot  -> {"type":"array","items":{"type":"string"}}
# 2.43.1, another   -> {"type":"boolean","default":[]}
```

**Expected:** one release serves one document and one set of schemas, byte for byte, on every
boot. Where two members collide, the resolution is deterministic, and ideally the collision is
reported rather than resolved silently.

**Actual:** each boot draws. Seen so far on 2.43.1: `CategoryOption.aggregationType` and
`CategoryOptionParams.aggregationType` (enum or boolean, with `required` following), the branch order
of `Instant`, `required` on `ObjectReport`, `TypeReport`, `Grid` and `MetadataExportParams`, and the
parameters of the `outlierDetection`, `trackedEntities/query` and `files/style` paths. On 2.42.6:
`Page.items`, whether an `EntityType` component exists at all, `SchemaObject.$ref` (`string` or
`any`), the `Instant` order, and several `required` lists. The `headers` parameter above is not even a
valid schema on the losing boot: a boolean whose default is an array.

**Impact:** anything generated from either surface depends on which boot it read. The committed
v43 tree carried `aggregationType: bool` for months because the capture happened to hit the boolean
boot, which is what entry #95 recorded as a database-state effect. A diff between two captures of
the same release is noise, so drift between releases cannot be read off a diff either.

**Workaround in this repo:** the codegen pins every property seen to move before emitting models:
`pin-boot-dependent-shapes` in `packages/dhis2w-codegen/src/dhis2w_codegen/spec_patches.py` for the
OpenAPI document, and `packages/dhis2w-codegen/src/dhis2w_codegen/schema_patches.py` for
`/api/schemas`. The raw captures are committed as they arrived. `infra/scripts/openapi_stability.sh`
boots a major several times, and `d2w dev codegen oas-flips` lists the JSON pointers that differ
between captures, so a new pin or major is sampled before it is trusted.

**How to know it's fixed:** `openapi_stability.sh vN <dir> 5` reports no differences on a release,
and the `/api/schemas` probe above answers the same on every boot.

---

### 144. `GET /api/metadata/dependencies` is documented to answer `MetadataExportParams`, the request-parameter bag, not the export bundle it returns

2.44 adds `GET /api/metadata/dependencies?objects=<type>:<uid>`, a multi-object
dependency export. The OpenAPI document gives it one optional `objects` parameter
and a single `200` response typed `MetadataExportParams`, which is the bag of
export *request* parameters. The endpoint answers a metadata export bundle, refuses
a call without `objects` with a `409` the document does not declare, and accepts
one type today. The same wrong `200` type sits on the seven older export routes
on every major.

**Observed on:** `2.44-SNAPSHOT` rev `c48aedc` (`dhis2/core-dev@sha256:4807b025...`), local stack
with the Sierra Leone seed, 2026-10-06. The seven older routes carry the same `$ref` in the
committed `generated/v{41,42,43}/openapi.json` captures of `2.41.10`, `2.42.6` and `2.43.1`.

**Status (2026-10-06):** new, from the OpenAPI audit of the re-pinned v44 preview.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL for the export routes that exist on v42. `GET /api/metadata/dependencies` is not routed (404 Tomcat HTML) and absent from the document; the `200` of `/api/metadata/` and `/api/{categoryCombos,dashboards,dataElementGroups,dataSets,optionSets,programs}/{uid}/metadata` is `$ref MetadataExportParams` (`classes`, `defaults`, `inclusionStrategy`, ...), while `GET /api/dataSets/BfMAe6Itzgt/metadata` answers a bundle keyed `attributes`, `categories`, ..., `sections`, `system`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL for the seven older export routes; the new route does not exist on this major. `/api/metadata/` and `/api/{categoryCombos,dashboards,dataElementGroups,dataSets,optionSets,programs}/{uid}/metadata` type their `200` as `$ref: #/components/schemas/MetadataExportParams` in the live local document, on play and in the committed capture alike, while `GET /api/dataSets/BfMAe6Itzgt/metadata` answers `200` with a bundle (`attributes`, `categories`, ..., `sections`, `system`). `GET /api/metadata/dependencies` answers a Tomcat `404` "No static resource", and the document has no such key, so the `objects` and `409` half of the entry is 2.44-only.

**Repro:**

```bash
U=http://localhost:8080
curl -su admin:district $U/api/openapi/openapi.json | jq -c '.paths."/api/metadata/dependencies".get|{p:[.parameters[]|{name,required,schema}],r:(.responses|map_values(.content."application/json".schema))}'
# -> {"p":[{"name":"objects","required":null,"schema":{"type":"array","items":{"type":"string"}}}],"r":{"200":{"$ref":"#/components/schemas/MetadataExportParams"}}}
curl -su admin:district "$U/api/metadata/dependencies"
# -> 409 E6028 "At least one `objects` parameter must be given, of the form `type:id`"
curl -su admin:district "$U/api/metadata/dependencies?objects=BfMAe6Itzgt"
# -> 409 E6024 "... not of the form `type:id`"
curl -su admin:district "$U/api/metadata/dependencies?objects=dataSet:BfMAe6Itzgt"
# -> 409 E6029 "Type `dataSet` is not yet available for multi-object dependency export, use that
#    type's single-object metadata endpoint instead. Available types: optionSet"
curl -su admin:district "$U/api/metadata/dependencies?objects=optionSet:OGmE3wUMEzu" | jq -c keys
# -> ["optionSets","options","system"]
curl -su admin:district $U/api/dataSets/BfMAe6Itzgt/metadata | jq -c keys
# -> ["attributes","categories","categoryCombos", ..., "sections","system"]  (same `$ref` in the document)
```

**Expected:** each export route's `200` is typed as the export bundle (`system` plus resource
collections, the shape `/api/metadata` serves); `objects` is marked required with its `type:id`
form and the accepted types described; the `409` refusals are declared.

**Actual:** the `200` of `/api/metadata/dependencies`, `/api/metadata/` and
`/api/{categoryCombos,dashboards,dataElementGroups,dataSets,optionSets,programs}/{uid}/metadata`
is `$ref: #/components/schemas/MetadataExportParams`, the request-parameter bag (`classes`,
`defaults`, `inclusionStrategy`, `objectExportWithDependencies`, ...). The new route's `objects`
is optional, its description is `"?"`, and no `409` is declared, although every call without a
well-formed `optionSet:<uid>` answers one (`E6028`, `E6024`, `E6029`, `E1113` for an unknown UID).

**Impact:** a generated client parses an export as `MetadataExportParams` and loses every
resource collection, or fails validation; the document gives no hint which types the
dependency export accepts.

**Workaround in this repo:** none needed yet: no hand-written module calls these routes through
the generated `MetadataExportParams`; `d2w metadata export` parses `/api/metadata` into the
`extra="allow"` `MetadataBundle` in
`packages/dhis2w-core/src/dhis2w_core/v{41,42,43,44}/plugins/metadata/models.py`.

**How to know it's fixed:** the `jq` above shows a bundle schema (or a `$ref` to one) for the
`200` of all eight routes, and `objects` carries `required: true`.

### 148. `ImportConflicts.conflicts` is documented as a boolean, while the wire carries the list of conflicts

**Observed on:** `play.im.dhis2.org/stable-2-41-10` (`2.41.10`), `stable-2-43-2` (`2.43.2`) and `dev`
(`2.44-SNAPSHOT`), 2026-10-27, and the committed captures of `2.41.10.0`, `2.43.2.0` and the v44
preview `c48aedc`, which all type the property `boolean`. `2.42.7` is the exception: play's
`stable-2-42-7` documents the array, as the committed `2.42.6.0` capture did.

**Status on 2.42.7 (2026-10-27):** STILL on the local stack: four fresh boots of `dhis2/core:2.42.7.0` on an
empty database (the codegen capture plus three from `infra/scripts/openapi_stability.sh`) document
the boolean, while play's long-running `stable-2-42-7` documents the array, so which shape wins
depends on the instance (#133).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `#/components/schemas/ImportConflicts/properties/conflicts` is `{"type":"boolean"}` in the live local document, on play `2.43` and in the committed `generated/v43/openapi.json`. A local `POST /api/dataValueSets?dryRun=true` with an unknown data element answers `409` whose `response.conflicts` is a one-element list (`E8003`). `ImportConflicts` is still the `200` of `POST /api/synchronization/dataPush` only.

**Repro:**

```bash
# The document: boolean on 2.41, 2.43 and 2.44.
curl -sL --location-trusted -u admin:district https://play.dhis2.org/2.43/api/openapi/openapi.json \
  | jq -c '.components.schemas.ImportConflicts.properties.conflicts'
# {"type":"boolean"}

# The wire: an import summary (the same `ImportConflicts` type) carries a list.
curl -s -u admin:district -H 'Content-Type: application/json' -X POST \
  'https://play.im.dhis2.org/stable-2-43-2/api/dataValueSets?dryRun=true' \
  -d '{"dataValues":[{"dataElement":"nope1234567","period":"202501","orgUnit":"ImspTQPwCqd","value":"1"}]}' \
  | jq -c '.response.conflicts'
# [{"objects":{"args":"[nope1234567]"},"value":"Data set detection failed, ...","errorCode":"E8003","indexes":[0]}]
```

**Expected:** `ImportConflicts.conflicts` is `{"type":"array","items":{"$ref":"#/components/schemas/ImportConflict"}}`
on every boot of every release, as play's `2.42.7` documents it.

**Actual:** `{"type":"boolean"}` on most documents. `ImportConflicts` is the `200` of
`POST /api/synchronization/dataPush`.

**Impact:** a client generated from the document types the conflict list as a boolean and fails
validation on the first response that carries a conflict.

**Workaround in this repo:** the `pin-boot-dependent-shapes` spec patch pins the property to the
array of `ImportConflict` before emission
(`packages/dhis2w-codegen/src/dhis2w_codegen/spec_patches.py`), so `generated/v{41,42,43,44}/oas/import_conflicts.py`
types `conflicts: list[ImportConflict] | None`.

**How to know it's fixed:** the first `jq` above prints the array shape on every boot.

---

### 155. v41 and v42 type `DataValueFollowUpRequest.dataElement` as a data set UID

The body of `PUT /api/dataValues/followup` names a data element, and the wire takes a data element
UID. The v42 document types the property `$ref: UID_DataSet`, and the v41 document inlines a UID
whose description reads "A UID for an DataSet object". From 2.43 on the same property is
`$ref: UID_DataElement`.

**Observed on:** `2.42.7` rev `633b694` (local stack, live document, and the committed capture),
2026-10-27; the committed `2.41.10.0` capture. The committed `2.43.2.0` and 2.44 `c48aedc` captures
type it `UID_DataElement`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 OpenAPI retest. The live document types `dataElement` as `$ref UID_DataSet`, while `PUT /api/dataValues/followup` with a data element UID (`DUSpd8Jq3M7`) answers 200.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE: the committed capture types `dataElement` as `$ref UID_DataElement`.

**Repro:**

```bash
curl -s -u admin:district https://play.im.dhis2.org/stable-2-42-7/api/openapi/openapi.json \
  | jq -c '.components.schemas.DataValueFollowUpRequest.properties.dataElement'
# 2.42.7  -> {"$ref":"#/components/schemas/UID_DataSet"}
# 2.41.10 -> {"type":"string","format":"uid",...,"description":"A UID for an DataSet object  \n(Java name `org.hisp.dhis.dataset.DataSet`)"}
# 2.43.2 / 2.44 -> {"$ref":"#/components/schemas/UID_DataElement"}
```

**Expected:** `dataElement` is typed as a data element UID on every major, as 2.43 and 2.44 type it.

**Actual:** v41 and v42 describe it as a data set UID. The pattern is the same 11-character UID, so
validation passes, but a client or a reader that follows the type names the wrong kind of object.

**Impact:** small: a generated client or documentation built from the v41 or v42 document tells
the caller to pass a data set where a data element belongs.

**Workaround in this repo:** none needed; the generated `DataValueFollowUpRequest.dataElement` is a
plain `str` on every major (`generated/v{41,42,43,44}/oas/data_value_follow_up_request.py`).

**How to know it's fixed:** the `jq` above prints `UID_DataElement` on a 2.41 and a 2.42 release.

---

### 156. The OpenAPI document types about ninety responses as `{"type":"any"}`, which is not an OpenAPI 3.0 type

`any` is not one of the OpenAPI 3.0 `type` values (`string`, `number`, `integer`, `boolean`,
`array`, `object`). The v42, v43 and v44 documents use it for the `200` of every
`/api/<type>/{uid}/{property}/gist` route and a few others, among them `/api/dataEntry/metadata`
(whose `200` description is `"?"`), `/api/me/settings/{key}` and
`/api/system/taskSummaries/{jobType}/{jobId}`. #133 records the same keyword on
`SchemaObject.$ref`.

**Observed on:** `2.42.7` rev `633b694` (live document, 2026-10-27) and `2.43.2` rev `13927ae`
(live document, 2026-10-27); the committed captures count 92 paths (111 `type: any` objects) on
`2.42.7`, 89 paths (108) on `2.43.2` and 89 paths (107) on 2.44 `c48aedc`. The `2.41.10` capture has none.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 OpenAPI retest: `/api/dataEntry/metadata` answers `{"application/json":{"type":"any"}}`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, locally, on play and in the committed capture alike.

**Repro:**

```bash
curl -s -u admin:district https://play.im.dhis2.org/stable-2-43-2/api/openapi/openapi.json > doc.json
jq -c '.paths["/api/dataEntry/metadata"].get.responses["200"]' doc.json
# {"description":"?","content":{"application/json":{"schema":{"type":"any"}}}}
jq '[.paths|to_entries[]|.key as $k|.value|to_entries[]|.value.responses? // {}|to_entries[]
     |.value.content? // {}|to_entries[]|select(.value.schema.type=="any")|$k]|unique|length' doc.json
# 89
```

**Expected:** a response whose shape is unknown is declared as an empty schema `{}` (any value) or
as `{"type":"object"}`, both valid OpenAPI 3.0.

**Actual:** `{"type":"any"}`, which a strict validator refuses and a generator has to special-case.

**Impact:** an OpenAPI 3.0 validator reports the document invalid, and a generator that does not
know the keyword fails or emits nothing for the response.

**Workaround in this repo:** `packages/dhis2w-codegen/src/dhis2w_codegen/oas_emit.py` maps
`type: any` to `typing.Any`.

**How to know it's fixed:** the second `jq` above prints `0`.

---

### 157. The OpenAPI document keys 117 to 122 paths with a `#operationName` fragment, which no client can call

When two operations share a path and a method, the generator keeps both by appending the operation
name after a `#`: `/api/apiToken/#getObjectListCsv`, `/api/dataValues/#saveDataValue`,
`/api/systemSettings/{key}#putSystemSettingPlain`. A path key with a fragment is not a URL template a
client can request (the fragment never reaches the server), and which of the colliding operations
gets the fragment is itself a boot draw (#133).

**Observed on:** `2.42.7` rev `633b694` (live document, 2026-10-27): 117 keys; `2.43.2` rev `13927ae`
(live document, 2026-10-27): the per-path document for `/api/routes` carries
`/api/routes/#getObjectListCsv`. The committed captures count 117 keys on `2.41.10` (without the
`/api` prefix, #123) and `2.42.7`, and 122 on `2.43.2` and 2.44 `c48aedc`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 OpenAPI retest. The live document carries `/api/systemSettings/{key}#putSystemSettingPlain` where the committed capture of another boot carries `#putSystemSettingTranslation`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL: 122 keys in the committed capture, and `/api/routes/#getObjectListCsv` in the live per-path document.

**Repro:**

```bash
curl -s -u admin:district https://play.im.dhis2.org/stable-2-42-7/api/openapi/openapi.json \
  | jq -r '.paths|keys[]|select(contains("#"))' | wc -l
# 117   (122 on 2.43.2)
curl -s -u admin:district https://play.im.dhis2.org/stable-2-42-7/api/openapi/openapi.json \
  | jq -r '.paths|keys[]|select(contains("#"))' | head -3
# /api/aggregateDataExchanges/#getObjectListCsv
# /api/analyticsTableHooks/#getObjectListCsv
# /api/apiToken/#getObjectListCsv
```

**Expected:** each path key is a callable template. Two operations that differ only in what they
consume or produce are one operation with several `content` entries, or are told apart by a
parameter the document declares.

**Actual:** the fragment is the only thing that keeps the two operations apart, and it moves between
boots of one image.

**Impact:** a client generated from the document gets methods whose URL contains `#...`, and a
tool that validates or diffs the document sees paths appear and disappear between boots.

**Workaround in this repo:** none needed: the code generator emits component schemas only, and the
hand-written accessors build their own URLs. The pointers in the findings table above encode the
fragment as `%23` (for example `~1api~1dataValues~1%23saveDataValue`).

**How to know it's fixed:** the first `jq` above prints `0`.

---

## Authentication: OAuth2, OIDC and tokens

**Summary.** The embedded OAuth2 authorization server and the OIDC provider configuration are hard to stand up and fail without saying why. The server needs a set of undocumented `dhis.conf` keys set together, mixes OAuth2 and OIDC naming across keys, docs and code, rotates its signing key on every start, refuses tokens it minted itself (`Invalid mapping claim`), answers misconfiguration with a generic 401 or a 500 HTML page instead of the RFC 6749 error JSON, and registers clients whose shape it then cannot serve: the multi-valued client fields change wire shape between majors and are dropped or refused silently, and 2.43.2 and 2.44 add registration rules worded as a missing property. A client cannot tell a configuration error from a credential error, and a token-based integration breaks on every server restart.

**Versions affected:** 2.41.10 (6 of 12), 2.42.7 (11 of 12), 2.43.2 (10 of 12), 2.44-SNAPSHOT `c48aedc` (7 of 12). Not retested or inconclusive: 1 on 2.41.10, 1 on 2.43.2, 4 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#4](#4-dhis2-oauth2-authorization-server-requires-10-undocumented-dhisconf-keys-all-set-together-or-authorizetoken-silently-degrade), [#4b](#4b-oauth2token-on-a-misconfigured-stack-returns-dhis2s-generic-401-instead-of-the-spring-as-error-json), [#4c](#4c-the-oauth2-signing-key-rotates-on-every-startup-so-every-outstanding-access-token-dies-v41-mints-an-opaque-token-and-issues-no-refresh-token-at-all), [#4d](#4d-dhis2-conflates-oauth2-and-oidc-across-its-config-keys-docs-and-code-paths), [#4h](#4h-dhis2-refuses-its-own-oauth2-jwts-with-invalid-mapping-claim-whatever-the-resolved-users-openid-says), [#9](#9-dhis2s-strict-oidc-property-parser-rejects-entire-provider-config-on-typos), [#39](#39-v41-oauth2-client-wire-shape--cid-not-clientid--strict-array-typed-multi-valued-fields), [#96](#96-on-2431-the-oauth2-authorization-server-500s-for-any-registered-client-whose-settings-or-grant-types-are-empty-and-post-apioauth2clients-creates-exactly-that-client), [#117](#117-the-multi-valued-oauth2-client-fields-take-arrays-on-v41-and-comma-separated-strings-on-v42v43-and-each-major-fails-silently-or-loudly-on-the-other-shape), [#120](#120-serverbaseurl-is-logged-as-invalid-for-a-value-that-satisfies-the-messages-own-rule-and-the-authorization-server-then-stamps-a-slashed-iss), [#134](#134-2427-2432-and-244-refuse-all-as-an-oauth2-client-scope-require-pkce-on-every-registered-client-and-report-the-scope-refusal-as-a-missing-required-property), [#154](#154-post-apiapitoken-drops-a-supplied-id-and-name-without-a-word).

### 4. DHIS2 OAuth2 Authorization Server requires 10+ undocumented `dhis.conf` keys all set together, or authorize/token silently degrade

**Observed on:** DHIS2 `2.42.4` (but the config surface is the same on 2.40–2.43).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, and the minimal configuration is now fatal rather than degraded: with `oauth2.server.enabled = on` as the only OAuth2 key (every `oidc.*` key and `server.base.url` commented out) DHIS2 does not finish starting; the log carries `UnsatisfiedDependencyException: Error creating bean with name 'OAuth2DynamicClientRegistrationController'` during context initialisation and `/api/me` never answers. With the full block in place the authorization server mounts (`/.well-known/openid-configuration` 200) and mints a token whose `iss` carries a trailing slash (`http://localhost:8080/`) that the configured `issuer_uri` does not, and the API refuses that token with `error_description="Invalid mapping claim"` whether or not the admin's `openId` is set (#4h); setting `issuer_uri` to the slashed form does not change the answer. Not applicable on `2.41.9.1`, which mounts no authorization server (`/oauth2/*` and the discovery document all redirect to the login page).

**Status (2026-09-11):** PARTIAL on `2.42.6` and `2.43.1`; not applicable on `2.41.10`. The minimal block boots clean on both later majors: with `oauth2.server.enabled = on` plus `server.base.url` and every `oidc.*` line removed, the context starts with zero `ERROR` lines, no `UnsatisfiedDependencyException` and no `OAuth2DynamicClientRegistrationController` failure, `/api/me` answers 200, and the whole authorization server mounts (discovery 200, jwks 200, `/oauth2/authorize` 302 to the login form, `/oauth2/token` 400 `{"error":"invalid_grant"}`). The 2026-09-07 reading that the minimal configuration is fatal does not hold on either release. What remains is the refusal: a token minted through the login form on that block is refused `401 ... "Found no matching DHIS2 user for the mapping claim: 'username' with the value: 'null'"`, because the default mapping claim is `username` and DHIS2's own JWT does not carry it. On `2.41.10` there is no authorization server to misconfigure at all: the same cycle boots with 0 `ERROR` lines and `/oauth2/authorize`, `/oauth2/token` and `/oauth2/jwks` all answer `404 text/html`, while `/.well-known/openid-configuration` redirects to the login app.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. The minimal-key variants need `dhis.conf` edits and restarts. With the full block the authorization server mounts (discovery 200 with `issuer` `http://localhost:8080/`, jwks 200, authorize 302 then a code, token 200), and every token it mints is refused `Invalid mapping claim` (#4h).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED, unchanged from rev `b732899`. With the full block, discovery, jwks, authorize and token all work, and the minted token is refused `Invalid mapping claim` (#4h).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, and the minimal half is now fatal at boot, as on the 2026-09-07 run of 2.43.1 (the 2026-09-11 run on 2.42.6 booted it clean). With `oauth2.server.enabled = on` as the only OAuth2 key (`server.base.url` and every `oidc.*` line removed), context initialisation fails: `UnsatisfiedDependencyException` from `OAuth2DynamicClientRegistrationController`, down to `IllegalStateException: The server base URL is not configured. Please set the 'server.base.url' property in dhis.conf.`, and `/api/me` answers 404. The cause is now named, but fatally. With `server.base.url` added (the entry's fix criterion), the boot has 0 ERROR lines and the authorization server mounts: discovery 200, jwks 200, authorize 302, token 400 `invalid_grant`. A token minted through the login is refused with `401 "Found no matching DHIS2 user for the mapping claim: 'username' with the value: 'null'"`, so the loop still does not work. Actual below now covers the fatal boot.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, and the minimal half is fatal again (the 2026-09-11 run on 2.43.1 booted it clean). With `oauth2.server.enabled = on` as the only OAuth2 key, context initialisation fails: `UnsatisfiedDependencyException` from bean `OAuth2DcrService`, down to `IllegalStateException: The server base URL is not configured. Please set the 'server.base.url' property in dhis.conf.`; `/api/me`, discovery and jwks answer 404. With `server.base.url` added, 0 ERROR lines and the authorization server mounts (discovery 200 with `registration_endpoint`, jwks 200, authorize 302 to `/login/`, token 400 `invalid_grant`), but a token minted through the login is refused `401 "Found no matching DHIS2 user for the mapping claim: 'username' with the value: 'null'"`.

**Repro:**

Start with a `dhis.conf` that has only the minimum documented OAuth2 key:

```properties
oauth2.server.enabled = on
```

Behaviour:

```bash
# AS endpoints 404 or 500 randomly:
curl -sI 'http://localhost:8080/oauth2/authorize?response_type=code&client_id=foo&redirect_uri=http://localhost:8765&scope=openid+email&state=x&code_challenge=y&code_challenge_method=S256'
# -> 500 "No AuthenticationProvider found for UsernamePasswordAuthenticationToken"

# Minting a token works...
curl -s -u foo:bar -X POST http://localhost:8080/oauth2/token -d 'grant_type=authorization_code&...'

# ...but the token is rejected on /api/*:
curl -H 'Authorization: Bearer <minted-token>' http://localhost:8080/api/me
# -> 401 with "Invalid issuer" buried in logs
```

You have to add ALL of the following to get a working flow:

```properties
# 1. Mount the AS:
oauth2.server.enabled = on
# 2. Set the issuer URL that lands in JWT `iss` claims:
server.base.url = http://localhost:8080
# 3. Tell the API-side JWT filter to accept Bearer tokens:
oidc.jwt.token.authentication.enabled = on
# 4. Wire the login form as the AS user-auth front-end:
oidc.oauth2.login.enabled = on
# 5. Register the AS as a generic OIDC provider so the API-side validator
#    can resolve the issuer. 10 keys, all required, NO defaults:
oidc.provider.dhis2.client_id         = ...
oidc.provider.dhis2.client_secret     = ...
oidc.provider.dhis2.issuer_uri        = ...
oidc.provider.dhis2.authorization_uri = ...
oidc.provider.dhis2.token_uri         = ...
oidc.provider.dhis2.jwk_uri           = ...
oidc.provider.dhis2.user_info_uri     = ...
oidc.provider.dhis2.redirect_url      = ...
oidc.provider.dhis2.scopes            = ...
oidc.provider.dhis2.mapping_claim     = ...
```

Omit any of those 10 `oidc.provider.dhis2.*` keys and the generic provider
parser falls back silently — not to a discovery from `issuer_uri` (which
would be reasonable) but to "no provider registered", so minted tokens 401
on the API.

**Expected:**
- `oauth2.server.enabled = on` should be enough to get a working
  self-contained AS + API-side validation loop.
- Or, the `oidc.provider.dhis2.*` keys should auto-derive from
  `issuer_uri` via OIDC discovery (`.well-known/openid-configuration`),
  which is standard.
- Or, at minimum, DHIS2 should log at `WARN` on startup when
  `oauth2.server.enabled = on` but the paired keys are missing, listing
  which ones it needs.

**Actual:** Silent misconfigurations. Errors surface much later (random
500s, 401s with "Invalid issuer" buried in Tomcat logs) rather than at
config-load time. On 2.42.7 and 2.43.2 the opposite extreme holds for the
minimal block: `oauth2.server.enabled = on` without `server.base.url` stops
the whole context from starting (`IllegalStateException: The server base URL
is not configured`), so the instance serves no API at all; with
`server.base.url` added the server mounts, but the tokens it mints are refused
on `/api/*` until the `oidc.*` keys are present.

**Impact:** Every first-time setup of the embedded AS costs hours. The
official docs list the flag but do not enumerate the full set of paired
keys needed for a functional loop.

**Workaround in this repo:** `infra/v{41,42,43}/dhis.conf` lists all 14 keys in
one labelled block with a one-line "why this exists" comment per key. See
`packages/dhis2w-core/src/dhis2w_core/oauth2_preflight.py` for a startup
check that verifies the server actually exposes the AS endpoints before
we try to drive a flow — gives a clean error message when the operator
has forgotten a key.

**Relevant DHIS2 source-side pointer:**
`org.hisp.dhis.security.config.AuthorizationServerEnabledCondition`
guards the AS. The generic OIDC provider is parsed by
`GenericOidcProviderConfigParser` — that's where
`.well-known/openid-configuration` auto-discovery should happen but
currently does not.

**How to know it's fixed:** A DHIS2 `dhis.conf` with only
`oauth2.server.enabled = on` + `server.base.url = <url>` yields a
working authorize/token/API loop, or startup logs list every missing
paired key with one line each.

---

### 4b. `/oauth2/token` on a misconfigured stack returns DHIS2's generic 401 instead of the Spring-AS error JSON

**Observed on:** DHIS2 `2.42.4`.

**Status on v42 and v43 (`2.42.6.0` and `2.43.1.0`, local stacks 2026-09-07):** PARTIAL. With `oauth2.server.enabled = off` the token endpoint now answers `401` with `Content-Type: application/json` rather than the login HTML page, so a client can at least parse the refusal; the body is DHIS2's own envelope (`{"httpStatus":"Unauthorized","httpStatusCode":401,"status":"ERROR","message":"Unauthorized"}`), not the Spring `OAuth2Error` JSON the entry asks for. Not applicable on `2.41.9.1` (no authorization server).

**Status (2026-09-11):** PARTIAL on `2.42.6` and `2.43.1`, byte-identical on the two majors, with one thing added: `/.well-known/openid-configuration` answers 302 with the authorization server off and 200 with it on, so the state is detectable even though the refusal is not. Not applicable on `2.41.10`, where there is no 401 to inspect — `GET` and `POST` on `/oauth2/token` and `/oauth2/token/`, with and without client basic credentials, all answer `302` to `http://localhost:8080/login` with an empty body, identical with `oauth2.server.enabled` on and off.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** PARTIAL, unchanged from 2.42/2.43. On play `dev` (authorization server off, discovery 302 to `/login/`), `POST /oauth2/token` with client credentials answers `401 application/json` `{"httpStatus":"Unauthorized","httpStatusCode":401,"status":"ERROR","message":"Unauthorized"}`, not an OAuth2 `error` body. With the server on, a bad client id answers `401 {"error":"invalid_client"}`, but a call with no client credentials at all answers `302 Location: /login/` with an empty body (not compared on 2.43).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL, unchanged from rev `b732899`. The play `dev` half was read on rev `1de7caa`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, unchanged from 2.42.6. With `oauth2.server.enabled = off`, `POST /oauth2/token` answers `401 application/json` `{"httpStatus":"Unauthorized","httpStatusCode":401,"status":"ERROR","message":"Unauthorized"}` with the seeded client's credentials and with bogus ones. That is the DHIS2 envelope, not an OAuth2 `error` body. Without credentials it answers `301` to `/oauth2/token/`, and discovery answers `302` to the login app (play `stable-2-42-7` the same).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, unchanged from 2.43.1. With `oauth2.server.enabled = off`, `POST /oauth2/token` answers `401 application/json` `{"httpStatus":"Unauthorized","httpStatusCode":401,"status":"ERROR","message":"Unauthorized"}` with the seeded client's credentials and with bogus ones; without credentials it answers `301` to `/oauth2/token/`. Discovery answers `302` to `/login/` and jwks `301` to `/oauth2/jwks/` (play 2.43.2: discovery ends on the login page, jwks `404 text/html`).

**Repro:**

Start DHIS2 with `oauth2.server.enabled = off` (the default), then hit
the token endpoint:

```bash
curl -si -u client:secret -X POST http://localhost:8080/oauth2/token \
  -d 'grant_type=refresh_token&refresh_token=bogus'
# HTTP/1.1 401 Unauthorized
# WWW-Authenticate: Basic realm="..."
# Content-Type: text/html
# ...  <-- DHIS2's generic unauth HTML page
```

The same call against a correctly-configured AS returns the Spring
`OAuth2Error` JSON:

```json
{"error":"invalid_grant","error_description":"..."}
```

**Expected:** Both states should return a JSON body with an OAuth2 error
code. Specifically: when the AS is off, the endpoint should 404 (route
not mounted), not 401 (route mounted but authentication failed). Right
now the caller can't distinguish "my refresh token expired" from "the
server doesn't actually have an AS running".

**Actual:** 401 HTML. This is the DHIS2 servlet filter chain catching
the request before the Spring Authorization Server's `/oauth2/*`
mappings are evaluated — and since the AS isn't mounted, nothing later
in the chain overrides the response.

**Impact:** Operators debugging an OAuth2 setup spend hours convinced
their credentials are wrong when the real problem is a missing
`oauth2.server.enabled = on` line. The HTML body is particularly
confusing because it looks like a full DHIS2 instance is up (and at
`/api/*` it is) — so why is the token endpoint returning an HTML login
page?

**Workaround in this repo:**
`packages/dhis2w-core/src/dhis2w_core/oauth2_preflight.py` probes the
`.well-known/openid-configuration` endpoint before we try to drive an
authorize/token flow. If the AS isn't up, we fail fast with a clean
error that points at the missing `dhis.conf` key.

**How to know it's fixed:** The repro above returns a JSON body with
`error` field, even when the AS is off — so callers can distinguish
states programmatically.

---

### 4c. The OAuth2 signing key rotates on every startup, so every outstanding access token dies; v41 mints an opaque token and issues no refresh token at all

The embedded authorization server generates a fresh JWT keystore on every start.
A refresh token minted before a restart still redeems afterwards, so a client
that kept one recovers; every access token minted before the restart is refused,
because the key that signed it no longer exists. `2.41.10` behaves differently
again: it mounts no authorization server, its `/uaa/oauth/token` endpoint mints
an **opaque** token that survives restarts, and it issues no refresh token to
rotate.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.41.10.0` (rev `1a3484f`), local stacks, `oauth2.server.jwt.keystore.generate-if-missing`
at its default.

**Status on v42 and v43 (`2.42.6.0` and `2.43.1.0`, local stacks 2026-09-07):** PARTIAL. A refresh token minted before `docker restart dhis2` is accepted after it: `POST /oauth2/token` with `grant_type=refresh_token` answers 200 with a new token pair on both releases. The access token minted before the restart is refused afterwards with `error_description="An error occurred while attempting to decode the Jwt: Signed JWT rejected: Another algorithm expected, or no matching key(s) found"`, so the signing key still changes on every start and every outstanding access token dies with it; a client that holds the refresh token recovers, one that holds only the access token does not. Not applicable on `2.41.9.1`.

**Status (2026-09-11):** PARTIAL on `2.42.6` and `2.43.1`, byte-identical on the two majors: the `kid` rotates across a `--force-recreate`, the pre-restart access token 401s with the message above, and the pre-restart refresh token still redeems `200` with a fresh pair. Inverted on `2.41.10`, which is why the entry now carries both halves: there is no embedded JWT keystore on that major, `/uaa/oauth/token` mints the opaque single-segment token above, the identical string comes back from every later mint and still answers 200 after five container recreates, and no `refresh_token` is ever issued.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. Key rotation needs a restart. The half that can be observed holds: a refresh token redeems 200 with a new pair (`expires_in` 299) and `/oauth2/jwks` publishes one RSA key. The v41 half does not apply: `client_credentials` answers `400 unauthorized_client` and `password` answers `400 unsupported_grant_type`, so the client's grant types are enforced.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, unchanged from 2.42.6. A token pair was minted on a stock boot (`kid` `1a6f3cdf-...`), then `make down` / `make up` on the stock `dhis.conf`. The `kid` became `a8dd7d66-...`. The old access token, still within its 300 s life, answers `401 "Signed JWT rejected: Another algorithm expected, or no matching key(s) found"`. The old refresh token redeems `200` with a new pair (`expires_in` 299, plus an `id_token`). The boot log says why: `WARN No keystore configuration provided. Generating a new ephemeral RSA key pair. (AuthorizationServerConfig.java)`. The `kid` changed on all eight boots of this batch.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, unchanged from 2.43.1. A pair was minted on a stock boot (`kid` `ad114d7e-...`), then `make down` / `make up` on the stock `dhis.conf`; the `kid` became `eded7d51-...`. The old access token, still inside its 300 s life, answers `401 "Signed JWT rejected: Another algorithm expected, or no matching key(s) found"`, and the old refresh token redeems `200` with a new pair (`expires_in` 299, plus an `id_token`). The boot log says `WARN No keystore configuration provided. Generating a new ephemeral RSA key pair.` The `kid` changed again on every later boot.

**Repro (v42 / v43):**

```bash
U=http://localhost:8080
# 1. Mint a pair through the authorization-code flow, keep both tokens.
curl -s "$U/oauth2/jwks" | jq -r '.keys[0].kid'
# -> 5b8c2be7-3a2e-479d-b3a6-c7a3a6bf4762

docker compose -f infra/docker-compose.yml up -d --force-recreate dhis2

curl -s "$U/oauth2/jwks" | jq -r '.keys[0].kid'
# -> 77defe67-7e1e-4a08-ab10-846b617f6429        the key rotated

curl -si -H "Authorization: Bearer $SAVED_ACCESS" "$U/api/me" | grep -i www-authenticate
# -> error_description="An error occurred while attempting to decode the Jwt: Signed JWT rejected:
#    Another algorithm expected, or no matching key(s) found"

curl -s -u "$CLIENT:$SECRET" -X POST "$U/oauth2/token" \
  -d "grant_type=refresh_token&refresh_token=$SAVED_REFRESH" | jq 'keys'
# -> 200 with a fresh access_token + refresh_token, expires_in 299
```

**Repro (v41):**

```bash
U=http://localhost:8080
curl -s -u "$CLIENT:$SECRET" -X POST "$U/uaa/oauth/token" \
  -d 'grant_type=password&username=admin&password=district' | jq .
# -> {"access_token":"oA_8cA1AW6uwR-eGZVRC0Ai9Mu0","token_type":"bearer","expires_in":43199,"scope":"ALL"}
#    one segment, not a JWT; no refresh_token key at all
curl -s -u "$CLIENT:$SECRET" -X POST "$U/uaa/oauth/token" -d 'grant_type=refresh_token&refresh_token=x'
# -> {"error":"invalid_grant","error_description":"Invalid refresh token"}
```

The identical opaque string comes back from every later mint and still answers `/api/me` 200 after
five `--force-recreate` cycles.

**Expected:** the keystore is persistent by default — written beside `dhis.conf` or derived from a
seed — so tokens issued before a graceful restart keep working, which is the point of having
refresh tokens. On v41, that a token endpoint issues a refresh token at all.

**Actual:** on v42 and v43 the key rotates on every start and every outstanding access token dies
with it; only a client holding the refresh token recovers. On v41 there is nothing to rotate and
nothing to refresh: one opaque credential with a twelve-hour life and no rotation path. The
client's stored `grantTypes` does not gate the grant either — a client whose `grantTypes` is `[]`
is served both `password` and `client_credentials`.

**Impact:** any rolling restart logs out every client that holds only an access token — mobile
apps, dashboards, MCP sessions. On v41 a compromised credential cannot be rotated short of
deleting the client.

**Workaround in this repo:** none in code; `d2w profile login` is rerun after a restart. A real fix
is infrastructure — an explicit persistent keystore through the `oauth2.server.jwt.keystore.*` keys.

**How to know it's fixed:** the `kid` at `/oauth2/jwks` is unchanged across a restart and an access
token minted before it still answers `/api/me` 200; on v41, `/uaa/oauth/token` returns a
`refresh_token` alongside the access token.

---

### 4d. DHIS2 conflates "OAuth2" and "OIDC" across its config keys, docs, and code paths

**Observed on:** DHIS2 `2.42.4`.

DHIS2 exposes an OAuth 2.1 Authorization Server. That's pure OAuth2 — issue access tokens, validate bearer tokens. Separately DHIS2 can *also* act as an OpenID Connect Provider — additional `id_token` JWT, `/userinfo` endpoint, `.well-known/openid-configuration` discovery.

These are different things and DHIS2 mixes them freely:

| Concern | DHIS2 `dhis.conf` key |
| --- | --- |
| Turn on the Authorization Server (OAuth2) | `oauth2.server.enabled` |
| Accept Bearer tokens at `/api/*` (OAuth2) | `oidc.jwt.token.authentication.enabled` |
| Wire the login form (OAuth2) | `oidc.oauth2.login.enabled` |
| Register a generic OIDC provider (either OAuth2 or OIDC role) | `oidc.provider.<name>.*` |

So a pure OAuth2 setup (no OIDC extras) still requires `oidc.*` keys set. The `oidc.*` prefix implies ID-token semantics that are orthogonal. Users reading the config can't tell which parts are OAuth2 and which are OIDC.

**Status (2026-09-07):** unchanged terminology across `2.41.9.1`, `2.42.6.0` and `2.43.1.0`; the same `oidc.*` keys drive both the login provider and the API-side JWT validator.

**Status (2026-09-11):** STILL on all three, and sharper than the entry states it. With the full typo-free block `/api/loginConfig` reports `"oidcProviders": []` — no login-side provider — while that same block is what makes the API-side validator resolve the issuer, which a cycle with the authorization server off but the block kept demonstrates by refusing a replayed token with `Invalid issuer`. On `2.41.10` the conflation is starker still: `oauth2.server.enabled` mounts nothing, and the ten `oidc.provider.dhis2.*` keys are the only configuration producing observable OAuth2 behaviour.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, by observation: the working configuration is still the `oidc.*` block. With it `/api/loginConfig` reports `"oidcProviders": []`, yet the API-side validator resolves the issuer (the refusal is `Invalid mapping claim`, not `Invalid issuer`). The key split itself was not re-verified by restart.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, by observation, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, by observation. The working configuration is still the `oidc.*` block beside `oauth2.server.enabled`; `/api/loginConfig` reports `"oidcProviders": []`, yet the API-side validator resolves the issuer, since a token minted by the authorization server is refused `Invalid mapping claim` rather than `Invalid issuer`. The key split was not re-verified by restart.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, by observation. The running `dhis.conf` that produces working OAuth2 is `oauth2.server.enabled = on` plus `oidc.jwt.token.authentication.enabled`, `oidc.oauth2.login.enabled` and the `oidc.provider.dhis2.*` block, while `/api/loginConfig` reports `"oidcProviders": []`; the API-side validator resolves the issuer (the refusal is `Invalid mapping claim`, #4h, not `Invalid issuer`). The key split itself was not re-verified by restart.

**Expectation:** DHIS2 config keys should split cleanly — `oauth2.*` for the Authorization Server, `oidc.*` only for the extra OIDC features. Right now you can't opt into OAuth2 without setting 10+ `oidc.*`-prefixed keys, which makes it look like you're configuring OIDC when you're not.

**Impact for us:** We're implementing a pure OAuth2 integration — access tokens, PKCE, refresh tokens. We do NOT parse `id_token`, do NOT hit `/userinfo`, do NOT do discovery. The profile's `auth` kind is `"oauth2"` and the CLI lives under `d2w profile login/logout/bootstrap` (protocol-neutral verbs). We deliberately did not call the namespace `oidc` — that would mis-describe what the code does.

**How to know it's fixed:** DHIS2 docs for "enable the embedded OAuth2 Authorization Server" give a minimal config block using only `oauth2.*` keys.

---

### 4h. DHIS2 refuses its own OAuth2 JWTs with `Invalid mapping claim` whatever the resolved user's `openId` says

The API-side validator refuses a token the instance's own authorization server
just minted, and the refusal does not move with the user's `openId`. Setting
`openId` to the value the JWT carries, clearing it, and restoring it all produce
the byte-identical `Invalid mapping claim`, so the `openId` lookup the original
entry blamed is not what refuses. The message is also terse: it names neither
the claim it looked for nor the value it read.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`) and `dhis2/core:2.42.6.0` (rev `dd8bdbb`),
local stacks, the full `dhis.conf` OAuth2 block, `oidc.provider.dhis2.mapping_claim = sub`, the
seeded client `dhis2w-local`. Not applicable on `2.41.10`, which mounts no authorization
server and so has neither the JWT nor the `mapping_claim` lookup.

**Status on v42 and v43 (`2.42.6.0` and `2.43.1.0`, local stacks 2026-09-07):** superseded by a different refusal. With the seeded client, the full `dhis.conf` block and `admin.openId = admin`, the headless code flow mints a token (`sub=admin`, `aud=dhis2w-local`, `iss=http://localhost:8080/`) and `/api/system/info` answers `401 error="invalid_token", error_description="Invalid mapping claim"`; removing the admin's `openId` and restoring it changes nothing, and neither does spelling `issuer_uri` with the trailing slash the token carries. The "Found no matching DHIS2 user" symptom the entry then described is not reachable on these releases because the token is refused one step earlier.

**Status (2026-09-11):** INVERTED on `2.42.6` and `2.43.1`, which is why the entry above now describes what holds rather than the empty-`openId` premise it was filed on. Three replays of one token, with `openId` set to `admin`, cleared, and restored, gave byte-identical `Invalid mapping claim` refusals on both majors, so the `openId` lookup is not the refusing step. Not applicable on `2.41.10`: `/api/me` answers `200` with `openId` set and after `PATCH replace /openId ""` alike, because that major has no authorization server and no JWT to validate.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A PKCE token (`sub=<username>`, `aud=dhis2w-local`, `iss=http://localhost:8080/`, `scope:["openid"]`) is refused on `/api/me` with `401 error="invalid_token", error_description="Invalid mapping claim"`, byte-identical with the user's `openId` equal to `sub`, cleared, and set to another value (tested on a throwaway user). The admin's token (`openId` `admin`) and the `id_token` are refused the same way, while `/userinfo` accepts the same access token (200 `{"sub":...}`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. The refusal's `WWW-Authenticate` also advertises `resource_metadata="http://localhost:8080/.well-known/oauth-protected-resource"`, a URL that answers `302` to the login app anonymously and a Tomcat `404` with credentials.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. With the seeded client (registered with the OpenID scopes and PKCE, #134), the stock `infra/v43/dhis.conf` and `admin.openId = admin`, `examples/client/oidc_login.py` completes the headless PKCE code flow with `scope=openid` and the first `GET /api/system/info` with the token answers `401` `Invalid mapping claim`. Not re-run with `openId` cleared or changed.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `examples/client/oidc_login.py` completes the headless PKCE flow with the seeded client (`scope=openid`, since 2.42.7 refuses `ALL`, #134) and mints a token with `sub=admin`, `aud=dhis2w-local`, `iss=http://localhost:8080/`, `scope:["openid"]`; `/api/system/info` and `/api/me` answer `401` `Invalid mapping claim`, byte-identical across three replays with `admin.openId` set to `admin`, cleared, and restored. `/userinfo` accepts the same token (200 `{"sub":"admin"}`), and unlike 2.44 the `WWW-Authenticate` header carries no `resource_metadata`.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; ADMIN=M5zQapPyTZI

# 1. Mint a token through the authorization-code flow. Its payload:
#    {"sub":"admin","aud":"dhis2w-local","iss":"http://localhost:8080/","scope":["ALL"], ...}

# 2. admin's openId already matches the JWT's `sub`:
curl -s -u $A "$U/api/users/$ADMIN?fields=openId"        # -> {"openId":"admin"}

# 3. Use the token:
curl -si -H "Authorization: Bearer $TOKEN" "$U/api/me" | grep -i www-authenticate
# -> WWW-Authenticate: Bearer error="invalid_token", error_description="Invalid mapping claim", ...

# 4. Clear openId and replay the same token — byte-identical refusal:
curl -s -u $A -X PATCH -H 'Content-Type: application/json-patch+json' \
  -d '[{"op":"replace","path":"/openId","value":""}]' "$U/api/users/$ADMIN"
curl -si -H "Authorization: Bearer $TOKEN" "$U/api/me" | grep -i www-authenticate
# -> identical

# 5. Restore it — still identical.
```

For contrast, a boot with no provider configured at all refuses with the long form,
`Found no matching DHIS2 user for the mapping claim: 'username' with the value: 'null'`, which is
what a genuine user-lookup failure reads like.

**Expected:** the resource server authenticates a token its own authorization server minted for a
user it just logged in, without an out-of-band identity-mapping column. Failing that, the refusal
names the claim it looked for and the value it read, the way the `Found no matching DHIS2 user`
form does.

**Actual:** `401 error="invalid_token", error_description="Invalid mapping claim"` on every
attempt, indifferent to `openId`. The token's `iss` carries a trailing slash
(`http://localhost:8080/`) that the configured `issuer_uri` does not (#120), which is the nearest
visible candidate for what actually refuses, but spelling `issuer_uri` with the slash does not
change the answer either.

**Impact:** every OAuth2 walkthrough on these two majors stops at the first API call after a
successful login and a structurally valid token. The message gives a caller nothing to act on: no
claim name, no value, no hint that the issuer is involved.

**Workaround in this repo:** none that reaches the API. `infra/scripts/seed_auth.py`'s
`ensure_user_openid_mapping` still PATCHes `admin.openId = "admin"` once, which is correct and
cheap but not sufficient on these releases;
`packages/dhis2w-client/src/dhis2w_client/errors.py` parses the `WWW-Authenticate` header so the
user sees the refusal rather than a bare 401. Profile login against `2.42.6` and `2.43.1` stops at
the API.

**Relevant DHIS2 source-side pointer:**
`org.hisp.dhis.security.oidc.Dhis2JwtAuthenticationManagerResolver` holds both the
`userinfo.openid` lookup and the mapping-claim branch; `Invalid mapping claim` and `Found no
matching DHIS2 user for the mapping claim` are both grep-able there.

**How to know it's fixed:** a token minted by the instance's own authorization server answers
`/api/me` 200, or the refusal names the claim and the value it read.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_4_live_verifier`

---

### 9. DHIS2's strict OIDC property parser rejects entire provider config on typos

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status per major (local stacks, 2026-09-07):** STILL on `2.41.9.1`: one unknown key (`oidc.provider.dhis2.logo_image`) makes the parser log `contains an invalid property: 'logo_image', did you mean: 'login_image'` and `Failed to configure the provider successfully`, and `/api/loginConfig` lists no provider until the key is removed. Inconclusive on `2.42.6.0` and `2.43.1.0`: `/api/loginConfig` lists no `oidcProviders` on those releases with the full, typo-free block either, so the read that shows the provider vanishing on v41 shows nothing there; the parser's log lines were not captured on those two.

**Status (2026-09-11):** STILL on `2.41.10`, and the split the 2026-09-07 run could not decide is now decided the other way on the later majors. On `2.41.10` a boot carrying a misspelled known key and an unknown one logs exactly the entry's three lines — `contains an invalid property: 'authorization_url', did you mean: 'authorization_uri' ?`, the same for `'logo_image'` / `'login_image'`, then `contains one or more invalid properties. Failed to configure the provider successfully!`, the only 3 `ERROR` lines of that boot — and `/api/loginConfig` drops from one `dhis2` provider to `[]`. On `2.42.6` and `2.43.1` the same two keys produce no `GenericOidcProviderConfigParser` line and no `ERROR` line at all, and the provider still registers: a token minted on that boot is refused `Invalid mapping claim`, the branch that needs a resolved provider, rather than the `Invalid issuer` a boot with no provider produces. So the strict parser rejects on v41 and silently keeps the provider on v42 and v43, where the warning the entry asks for is absent rather than logged.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. The repro needs a misspelled `oidc.provider.*` key and a restart. On the current typo-free block the provider resolves (tokens are refused `Invalid mapping claim`, not `Invalid issuer`) and `/api/loginConfig` lists no `oidcProviders`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** INVERTED, unchanged from 2.42.6. A boot with `authorization_uri` misspelled `authorization_url` and an unknown `logo_image` logs no `GenericOidcProviderConfigParser` line and no ERROR line. `/api/loginConfig` lists no provider, as it does on a stock boot. A token minted on that boot is refused `Invalid mapping claim`, the resolved-provider branch, not `Invalid issuer`. So the provider is kept silently rather than rejected, and the warning the entry asks for is missing.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** INVERTED, unchanged from 2.43.1. A boot with `authorization_uri` misspelled `authorization_url` and an unknown `logo_image` logs no `GenericOidcProviderConfigParser` line and 0 ERROR lines, `/api/loginConfig` lists `[]` as on a stock boot, and a token minted on that boot is refused `Invalid mapping claim` (resolved-provider branch), not `Invalid issuer`. The provider is kept silently; the warning the entry asks for is absent.

**Repro:** Set an unknown key under `oidc.provider.dhis2.*` in `dhis.conf`:

```ini
oidc.provider.dhis2.logo_image = http://localhost:8080/logo.png
```

Restart DHIS2 and check the startup log:

```
ERROR GenericOidcProviderConfigParser — OpenID Connect (OIDC) configuration
      for provider: 'dhis2' contains an invalid property: 'logo_image',
      did you mean: 'login_image' ?
ERROR GenericOidcProviderConfigParser — OpenID Connect (OIDC) configuration
      for provider: 'dhis2' contains one or more invalid properties.
      Failed to configure the provider successfully! See previous errors...
```

Then attempt an OAuth2 login against DHIS2's own Spring AS and hit the API with the minted token:

```bash
TOKEN=...  # access_token returned by /oauth2/token
curl -H "Authorization: Bearer $TOKEN" http://localhost:8080/api/system/info
# 401 {"message":"invalid_token","devMessage":"Invalid issuer"}
```

**Expected:** DHIS2 logs a warning for the typo, skips the unknown property, and registers the provider with the properties that parsed cleanly. The token minted by its own AS should validate on `/api/*` calls.

**Actual:** the entire provider registration fails. `DhisOidcProviderRepository` stays empty for `dhis2`, so the API-side JWT validator doesn't trust `iss = http://localhost:8080` even though DHIS2's own AS just minted the token with that issuer. Every authenticated API call fails with `Invalid issuer`.

**Impact:** a single typo in the `oidc.provider.<id>.*` block silently breaks end-to-end auth without any runtime error after startup — the symptom surfaces much later (401 on every token-authed call) far from the cause (startup config parse). Easy to mis-diagnose as a token-signing or audience problem.

**Workaround in this repo:** `infra/v{41,42,43}/dhis.conf` now uses `login_image` / `login_image_padding` (the parser-accepted names, confirmed by GenericOidcProviderConfigParser.java's suggestion). Rebuilding the committed e2e dump picks up the fix. See docs/decisions.md for the original OIDC seed rationale.

**Expected improvement:** either warn-and-continue on unknown properties (so a typo doesn't brick the provider), or surface the full failure louder than a single `ERROR` line during startup (and explicitly on 401 with `Invalid issuer` when the corresponding issuer is a known-but-unregistered-provider mismatch).

**How to know it's fixed:** `logo_image` (or any other unknown key) in `oidc.provider.<id>.*` logs a warning at startup but the provider still registers. `curl -H "Authorization: Bearer <DHIS2-minted token>" /api/system/info` returns 200.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_9_live_verifier`

---

### 39. v41: OAuth2 client wire shape — `cid` (not `clientId`) + strict array-typed multi-valued fields

**Observed on:** DHIS2 `2.41.8.1` (`dhis2/core:41` from Docker Hub, `make dhis2-run DHIS2_VERSION=v41`). Login as `admin/district`.

**Status on v41 (`2.41.8.1`, local stack 2026-05-15):** still present, behaviour shifted from silent to loud. The original repro showed the server accepting the `clientId` body with `201 Created` while silently dropping the value (`cid` stayed empty). `2.41.8.1` now rejects the same body with `409 "Missing required property cid" E4000` instead. The underlying wire-shape divergence is unchanged — v41 still requires `cid` while v42 + v43 use `clientId` — so the per-version payload builders in `dhis2w_client.v{N}.oauth2_payload` stay.

**Status on v41 (`2.41.9.1`, local stack 2026-09-07):** STILL, with the refusal's shape moved a third time. The v42-shape body with comma-separated strings answers `500` (Jackson `Cannot construct instance of java.util.ArrayList ... from String value`, the failure the entry filed as a 400); `clientId` with arrays answers `409 E4000 "Missing required property cid"`; `cid` with arrays answers 201. The per-version builders stay. On `2.43.1.0` (control) the v42 shape with comma-separated strings answers 201 and round-trips, while the array shape answers 201 and stores none of the multi-valued fields (#117).

**Status (2026-09-11):** STILL on `2.41.10`, confirmed on the local stack and on both v41 play channels: `clientId` with array fields answers `409 E4000 "Missing required property `cid`"`, and `cid` with array fields answers `201` with both arrays read back intact. The document agrees — `OAuth2Client.cid` is a `string` with no `clientId` property, and `grantTypes` and `redirectUris` are both `{"type":"array","items":{"type":"string"}}`. One constraint the repro does not mention: `secret` is pinned to exactly 36 characters, so a shorter one is refused `409 E4002 "Allowed length range for property secret is [36 to 36], but given length was 6"`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT APPLICABLE. 2.44 takes the v42/v43 shape: the document has no `OAuth2Client` schema, only `Dhis2OAuth2Client`, and the v41 `cid` with arrays is refused ``409 E4000 "Missing required property `clientId`"``. `clientId` with comma-separated strings answers `201` and round-trips, while `clientId` with arrays answers `201` and stores none of the multi-valued fields (#117). `scopes: "ALL"` is refused on 2.44 (#134).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT APPLICABLE, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, the v42 shape. The `/api/schemas/oAuth2Client` klass is `Dhis2OAuth2Client` with `clientId`, `authorizationGrantTypes`, `redirectUris` and `scopes` all `TEXT`. Both v41-shape bodies (`cid` + `secret` + `grantTypes` arrays, and `cid` + `clientSecret` + arrays) are refused ``409 E4000 "Missing required property `clientId`"``, so the repro's statement that the `cid` body also works on v42 does not hold on 2.42.7.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE. 2.43.2 takes the v42 shape: the schema class is `Dhis2OAuth2Client` with `clientId` and no `cid`, and the v41 `cid` with arrays is refused ``409 E4000 "Missing required property `clientId`"``. `clientId` with comma-separated strings (scopes `openid,profile`) answers `201` and round-trips; `clientId` with arrays answers `201` and stores none of the multi-valued fields (#117).

**Repro (against any v41 instance):**

```bash
# v42-shape payload that works on v42 + v43 but fails on v41:
curl -sf -u admin:district -X POST 'http://localhost:8080/api/oAuth2Clients' \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "my-app",
    "clientId": "my-app",
    "clientSecret": "$2b$10$...",
    "clientAuthenticationMethods": "client_secret_basic,client_secret_post",
    "authorizationGrantTypes": "authorization_code,refresh_token",
    "redirectUris": "http://localhost:8765",
    "scopes": "ALL"
  }'
# v42 + v43: 201 Created.
# v41: 400 + Jackson MismatchedInputException
#      "no String-argument constructor to deserialize from String value"
#      (the multi-valued fields are typed as collections; v41 doesn't auto-coerce).

# v41 wire shape that works on v41 (and also on v42 + v43):
curl -sf -u admin:district -X POST 'http://localhost:8080/api/oAuth2Clients' \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "my-app",
    "cid": "my-app",
    "clientSecret": "$2b$10$...",
    "clientAuthenticationMethods": ["client_secret_basic", "client_secret_post"],
    "authorizationGrantTypes": ["authorization_code", "refresh_token"],
    "redirectUris": ["http://localhost:8765"],
    "scopes": ["ALL"]
  }'
# v41: 201 Created.
```

**Expected:** Either v41 accepts `clientId` + comma-separated strings (matching v42 + v43), or v42 + v43 keep accepting `cid`. The current state — silent property rename + Jackson strict-mode on collections — gives multi-version tooling no way to write one payload that works everywhere unless it deliberately emits both keys and uses arrays.

**Actual:** DHIS2 v42 renamed the OAuth2 client schema property from `cid` to `clientId` (Spring Authorization Server alignment) and gained lenient string-to-collection coercion. v41 still uses the original `cid` + strict Jackson collection deserialisation; payloads built against the v42-shape silently produce a client with no `clientId` (which makes `/oauth2/token` 401 with "invalid_client") or 400 on the array fields.

**Impact:** Any caller registering OAuth2 clients against a v41 server. Affects: this repo's `d2w profile register-app --auth oauth2 ...` CLI command, the seed pipeline's `_seed_auth_oauth2.py`, and any third-party tooling that posts to `/api/oAuth2Clients`.

**Workaround in this repo:** Per-version payload builders at `dhis2w_client.v{N}.oauth2_payload.build_register_payload`. `dhis2w_core.oauth2_registration.register_oauth2_client` connects, reads `client.version_key`, imports the matching builder, and posts the right shape. v41 builds with `cid` + arrays; v42 + v43 build with `clientId` + arrays (arrays work uniformly, so the divergence is only the key name).

**How to know it's fixed:** A single `{"clientId": "my-app", "clientAuthenticationMethods": "client_secret_basic,client_secret_post", ...}` payload registers an OAuth2 client identically on v41, v42, and v43.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_39_v41_oauth2_payload_with_clientid_persists_empty`, `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_39_workaround_v41_register_emits_cid_not_clientid`, `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_39_v41_live_oauth2_rejects_v42_shape`

---

### 96. On 2.43.1 the OAuth2 authorization server 500s for any registered client whose settings or grant types are empty, and `POST /api/oAuth2Clients` creates exactly that client

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`, buildTime
`2026-08-03`), with the full OAuth2 `dhis.conf` block from entry #4 in place.

**Status on v42 (`2.42.6.0`, local stack 2026-09-07):** STILL. The same sequence answers the same
`500` for the minimal client and after the `PUT` (the token endpoint then answers 401 rather than
500). Not run on `2.41.9.1`, which mounts no authorization server.

**Status (2026-09-11):** v43-only for the 500, with drift on both sides. On `2.42.6` the settings-nulling `PUT` now makes `POST /oauth2/token` answer `500 text/html` where the entry records a 401, so both authorization-server endpoints fail the same way there. On `2.41.10` the contrast case fails too: a registered and an unregistered `client_id` both draw `302 -> http://localhost:8080/login`, so v41's `/oauth2/*` is a plain login redirect rather than an OAuth2 endpoint — its real surface is `/uaa/oauth/*`, which answers a proper RFC 6749 JSON error.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. (a) `POST /api/oAuth2Clients` without `authorizationGrantTypes` answers `201` (2.44 fills default `clientSettings` and `tokenSettings`), after which `/oauth2/authorize` (PKCE S256, `scope=openid`) and `/oauth2/token` answer `500 text/html` "authorizationGrantTypes cannot be empty". (b) A `PUT` of a complete client without `clientSettings` answers `200` and drops both `clientSettings` and `tokenSettings`, after which authorize and token answer `500 text/html` "settings cannot be empty". An unregistered `client_id` still answers `400 [invalid_request]` as `text/html`, and `scopes: "ALL"` can no longer be registered (#134).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. A client posted without `authorizationGrantTypes` answers `201` and then makes `/oauth2/authorize` and `/oauth2/token` answer `500 text/html` "authorizationGrantTypes cannot be empty". A `PUT` of a complete client answers `200`, nulls `clientSettings` and `tokenSettings`, and then both endpoints answer `500 text/html` "settings cannot be empty". The entry's `client_credentials` token call cannot be staged on 2.44, because a client listing that grant is refused at registration with `409 E1004` (#134); `authorization_code` with PKCE was used instead.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL, run with `scope=openid` and PKCE S256 since 2.43.2 refuses `ALL` (#134). (a) `POST /api/oAuth2Clients` without `authorizationGrantTypes` answers 201, after which `/oauth2/authorize` and `/oauth2/token` answer `500 text/html` "authorizationGrantTypes cannot be empty". (b) A complete client authorizes (`302`) until a `PUT` of the same body without `clientSettings` answers 200 and drops both `clientSettings` and `tokenSettings`; authorize and token then answer `500 text/html` "settings cannot be empty". An unregistered `client_id` answers `400 text/html`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, run with `scope=openid` and PKCE S256 since 2.42.7 refuses `ALL` (#134). (a) `POST /api/oAuth2Clients` with only name, `clientId` and `clientSecret` answers 201, after which `/oauth2/authorize` and `/oauth2/token` answer `500 text/html` "authorizationGrantTypes cannot be empty". (b) A complete client authorizes (`302` to `/dhis-web-login/`) until a `PUT` of the same body answers 200 and drops both `clientSettings` and `tokenSettings`; authorize and token then answer `500 text/html` "settings cannot be empty". An unregistered `client_id` answers `400 text/html`. A client posted with `"scopes":["ALL"]` as an array also lands here (#134).

**Repro:**

```bash
B=http://localhost:8080; A=admin:district

# (a) A client posted without `authorizationGrantTypes` is accepted.
curl -s -m 30 -u $A -X POST $B/api/oAuth2Clients -H 'Content-Type: application/json' \
  -d '{"name":"probe","clientId":"probe-min","clientSecret":"s3cret"}' -w '\nHTTP %{http_code}\n'
# -> HTTP 201 {"httpStatus":"Created", ... "klass":"org.hisp.dhis...Dhis2OAuth2Client"}

curl -s -m 30 -o /dev/null -w '%{http_code} %{content_type}\n' \
  "$B/oauth2/authorize?response_type=code&client_id=probe-min&redirect_uri=http://localhost:9999/callback&scope=ALL"
# -> 500 text/html;charset=utf-8
#    Message: authorizationGrantTypes cannot be empty
#    java.lang.IllegalArgumentException: authorizationGrantTypes cannot be empty
#      org.springframework.util.Assert.notEmpty(Assert.java:398)
#      ...RegisteredClient$Builder.build(RegisteredClient.java:526)
#      org.hisp.dhis.security.oauth2.client.Dhis2OAuth2ClientServiceImpl.toObject(...:223)
#      org.hisp.dhis.security.oauth2.client.Dhis2OAuth2ClientServiceImpl.findByClientId(...:167)

# (b) A COMPLETE client works, until it is updated with the same body.
BODY='{"name":"probe","clientId":"probe-set","clientSecret":"s3cret",
       "authorizationGrantTypes":"authorization_code,refresh_token",
       "redirectUris":"http://localhost:9999/callback",
       "clientAuthenticationMethods":"client_secret_basic","scopes":"ALL"}'
CLIENT=$(curl -s -m 30 -u $A -X POST $B/api/oAuth2Clients -H 'Content-Type: application/json' \
  -d "$BODY" | python3 -c 'import sys,json;print(json.load(sys.stdin)["response"]["uid"])')   # $UID is readonly in bash

curl -s -m 30 -o /dev/null -w 'after POST: %{http_code}\n' \
  "$B/oauth2/authorize?response_type=code&client_id=probe-set&redirect_uri=http://localhost:9999/callback&scope=ALL"
# -> after POST: 302   (the flow works: a redirect to the login form)

curl -s -m 30 -u $A -X PUT "$B/api/oAuth2Clients/$CLIENT" -H 'Content-Type: application/json' -d "$BODY"
curl -s -m 30 -u $A "$B/api/oAuth2Clients/$CLIENT?fields=:owner"
# -> 200, and the read-back has lost `clientSettings` and `tokenSettings` entirely

curl -s -m 30 -o /dev/null -w 'after PUT: %{http_code}\n' \
  "$B/oauth2/authorize?response_type=code&client_id=probe-set&redirect_uri=http://localhost:9999/callback&scope=ALL"
curl -s -m 30 -o /dev/null -w 'token: %{http_code}\n' -X POST $B/oauth2/token \
  -u 'probe-set:s3cret' -d 'grant_type=client_credentials'
# -> after PUT: 500   token: 500
#    Message: settings cannot be empty
#    java.lang.IllegalArgumentException: settings cannot be empty
#      org.springframework.util.Assert.notEmpty(Assert.java:474)
#      ...settings.ClientSettings.withSettings(ClientSettings.java:109)
#      org.hisp.dhis.security.oauth2.client.Dhis2OAuth2ClientServiceImpl.toObject(...:219)
#      org.hisp.dhis.security.oauth2.client.Dhis2OAuth2ClientServiceImpl.findByClientId(...:167)

# (c) The contrast: an UNREGISTERED client_id is handled correctly.
curl -s -m 30 -o /dev/null -w '%{http_code}\n' \
  "$B/oauth2/authorize?response_type=code&client_id=no-such-client&redirect_uri=http://localhost:9999/callback&scope=ALL"
# -> 400, "[invalid_request] OAuth 2.0 Parameter: client_id"
```

**Expected:** `POST` / `PUT /api/oAuth2Clients` refuses a client the authorization server
cannot load, or the authorization server answers an OAuth2 error for one it cannot use. A
client the metadata API accepted with `201` should not make an unrelated endpoint throw.

**Actual:** `Dhis2OAuth2ClientServiceImpl.findByClientId` converts the stored row through
`toObject`, which asserts non-empty on two fields the write path never guarantees:
`ClientSettings.withSettings` (line 219) and `RegisteredClient$Builder.build` (line 223).
Either assertion failing surfaces as a raw Tomcat exception report — `500 text/html` with a
Java stack trace, no `error` / `error_description`, nothing an OAuth2 client library can
read. Two independent write paths reach that state on a stock instance:

- `POST /api/oAuth2Clients` accepts a body with no `authorizationGrantTypes` and answers
  `201`. A body using the v41 array spellings (`grantTypes`, `secret`) also answers `201`
  with every one of those fields silently dropped, per DHIS2_ISSUES.md #39 — so the shape a v41
  caller sends produces a v43 client that 500s.
- `PUT /api/oAuth2Clients/{uid}` with a body that omits `clientSettings` nulls the stored
  column, answering `200`. The client worked before the update and 500s after it, with no
  field the caller sent having changed.

The lookup is on the client_id, so the 500 hits both `/oauth2/authorize` and
`/oauth2/token`, and it is specific to a registered client: an unknown `client_id` correctly
answers `400 [invalid_request]`.

**Impact:** the authorization server is unusable against a local 2.43.1 seeded through the
metadata API, which is the only way this repo registers a client. This blocks entries #4,
#4b, #4c and #4h outright — no authorization code can be obtained, so no token can be minted
and none of the JWT-side behaviour is reachable. It also means an operator who edits an
OAuth2 client through the API breaks every login through it, with the client still listed and
looking correct.

**Workaround in this repo:** `infra/scripts/seed_auth.py::upsert_oauth2_client` deletes and
recreates the seed's client instead of `PUT`ting it, and the client body it posts carries the
grant types, redirect URIs and settings in the shape the release stores (#117), so the local
stacks reach the authorization code flow. A client written through `PUT` still loses its
settings; `d2w` exposes no client update.

**How to know it's fixed:** the `POST`-then-authorize sequence in (a) answers a redirect or an
OAuth2 JSON error rather than a `500`, and the `PUT` in (b) leaves `clientSettings` intact.

---

### 117. The multi-valued OAuth2 client fields take arrays on v41 and comma-separated strings on v42/v43, and each major fails silently or loudly on the other shape

`authorizationGrantTypes`, `redirectUris`, `scopes` and
`clientAuthenticationMethods` are stored as comma-separated strings on v42 and
v43 (the generated `Dhis2OAuth2Client` types them `str`, #52) and as arrays on
v41 (`OAuth2Client`, #39). Neither major refuses the other's shape usefully:
v42 and v43 answer `201` to the array body and store **none** of those fields,
while v41 answers `500` with a Jackson stack message to the comma-string body.
The v42/v43 half is the dangerous one, because the client exists afterwards and
the loss surfaces later as the #96 authorization-server 500.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.41.10.0` (rev `1a3484f`), local stacks, admin/district. Play channels were not used
(the repro writes).

**Status (2026-09-11):** STILL on `2.42.6` and `2.43.1` and exactly inverted on `2.41.10`, which is why the entry above carries both shapes. On the later majors the array body answers `201`, every multi-valued field reads back null, and `/oauth2/authorize` then answers `500 authorizationGrantTypes cannot be empty`. On `2.41.10` the array body is the one that works — `201`, and `?fields=:owner` reads back `"redirectUris":["http://localhost:8765"]` and `"grantTypes":["authorization_code","refresh_token"]`, both populated — while the comma-string body answers `500 "Cannot construct instance of java.util.ArrayList ... from String value"`. No field is silently lost on v41. One rendering detail worth a maintainer's eye while this is open: the sibling length refusal on the same resource reads `E4001 "Maximum length of property `id`is 11, but given length was 12"`, with no space before `is`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, the v42/v43 shape. The array body answers 201 and reads back none of `authorizationGrantTypes`, `redirectUris`, `scopes` and `clientAuthenticationMethods`, and `/oauth2/authorize` (PKCE, `scope=openid`) then answers 500 (`authorizationGrantTypes cannot be empty` in the log). The comma-string body answers 201, reads back all four, and authorize answers 302 to `/login/`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. The unauthenticated `/oauth2/authorize` for the array-bodied client answers `500 text/html`, a full Tomcat exception report with a Java stack trace (`IllegalArgumentException: authorizationGrantTypes cannot be empty`).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. A client posted with JSON arrays for `authorizationGrantTypes`, `redirectUris`, `clientAuthenticationMethods` and `scopes` answers 201, reads back with none of the four fields, and `/oauth2/authorize` then answers `500 text/html`. The comma-separated strings persist (the seed's client).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A client posted with JSON arrays for `authorizationGrantTypes`, `redirectUris`, `clientAuthenticationMethods` and `scopes` answers 201, reads back with none of the four fields (only the default `clientSettings` and `tokenSettings`), and `/oauth2/authorize` then answers `500 text/html` "authorizationGrantTypes cannot be empty". The comma-separated strings round-trip and authorize answers 302. Because the array is dropped before validation, `"scopes":["ALL"]` passes the #134 scope check that refuses `"scopes":"ALL"`.

**Repro (v42 / v43 — silent loss):**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'
curl -s -u $A -H "$H" -X POST $U/api/oAuth2Clients -w '\nHTTP %{http_code}\n' -d '{
  "name":"probe-arrays","clientId":"probe-arrays","clientSecret":"$2b$10$replaceWithABcryptHash",
  "clientAuthenticationMethods":["client_secret_basic"],"authorizationGrantTypes":["authorization_code","refresh_token"],
  "redirectUris":["http://localhost:8765"],"scopes":["ALL"]}'
# -> HTTP 201
curl -s -u $A "$U/api/oAuth2Clients?filter=clientId:eq:probe-arrays&fields=authorizationGrantTypes,redirectUris,scopes,clientAuthenticationMethods"
# -> {"oAuth2Clients":[{}]}          every multi-valued field is null
curl -s -o /dev/null -w '%{http_code}\n' "$U/oauth2/authorize?response_type=code&client_id=probe-arrays&redirect_uri=http://localhost:8765&scope=ALL"
# -> 500                              (#96: authorizationGrantTypes cannot be empty)

# The same body with comma-separated strings persists and the flow starts:
curl -s -u $A -H "$H" -X POST $U/api/oAuth2Clients -w '\nHTTP %{http_code}\n' -d '{
  "name":"probe-strings","clientId":"probe-strings","clientSecret":"$2b$10$replaceWithABcryptHash",
  "clientAuthenticationMethods":"client_secret_basic","authorizationGrantTypes":"authorization_code,refresh_token",
  "redirectUris":"http://localhost:8765","scopes":"ALL"}'
# -> HTTP 201, read-back carries every field, /oauth2/authorize -> 302 to the login page
```

**Repro (v41 — the exact inverse):**

```bash
# The array body is the shape v41 requires, keyed off `cid` (#39):
curl -s -u $A -H "$H" -X POST $U/api/oAuth2Clients -w '\nHTTP %{http_code}\n' -d '{
  "name":"probe-arrays","cid":"probe-arrays","secret":"'"$(python3 -c 'print("x"*36)')"'",
  "grantTypes":["authorization_code","refresh_token"],"redirectUris":["http://localhost:8765"]}'
# -> HTTP 201; ?fields=:owner reads back both arrays populated

# The comma-string body fails loudly:
# -> HTTP 500 "Cannot construct instance of java.util.ArrayList ... no String-argument constructor
#    ... (through reference chain: org.hisp.dhis.security.oauth2.OAuth2Client[\"redirectUris\"])"
```

**Expected:** one wire shape for one resource across majors; failing that, a `400` naming the field
whose JSON type the schema does not accept, on whichever major receives the wrong shape.

**Actual:** the shape is inverted between v41 and v42/v43, and neither side refuses the other
usefully — a silent `201` with four fields dropped on v42/v43, an untranslated Jackson `500` on
v41.

**Impact:** any caller that registers a client against more than one major: `d2w` client
registration, the seed, and every OAuth2 login on top of them. On v42 and v43 the write appears to
succeed and the failure arrives one authorization request later.

**Workaround in this repo:** `dhis2w_client.v42.oauth2_payload` and
`dhis2w_client.v43.oauth2_payload` emit comma-separated strings, `dhis2w_client.v41.oauth2_payload`
emits arrays keyed off `cid`, and `dhis2w_core.oauth2_registration` dispatches on
`client.version_key`; `infra/scripts/_seed_auth_oauth2.py` uses the same builders. The seed deletes
and recreates its client rather than `PUT`ting it (#96).

**Related:** #39 (the v41 wire shape and its `cid` key), #52 (no version-invariant generated
schema for either shape), #96 (what an empty `authorizationGrantTypes` does to the authorization
server).

**How to know it's fixed:** one shape round-trips on all three majors, or the wrong shape answers
`400` naming the field. Then the three `oauth2_payload` builders converge.

**Verifier:** `packages/dhis2w-client/tests/test_oauth2_payload_per_version.py` pins each tree's shape.

---

### 120. `server.base.url` is logged as invalid for a value that satisfies the message's own rule, and the authorization server then stamps a slashed `iss`

Every boot that carries `server.base.url = http://localhost:8080` logs a WARN
saying the value is not a valid URL and that an absolute URL **without a
trailing slash** is expected — which is exactly what the value is. The same
instance then stamps `iss` with a trailing slash on every token it mints, while
`oidc.provider.dhis2.issuer_uri` carries the unslashed form the operator
configured. Two surfaces disagree about a slash, and the one that complains is
complaining about the spelling it asked for.

**Observed on:** `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and `dhis2/core:2.43.1.0` (rev `9cbfbf3`),
local stacks, on every boot of the sweep including the repository's own tracked `dhis.conf`. Absent
on `dhis2/core:2.41.10.0`, which logs nothing of the kind.

**Status (2026-09-11):** new, raised by the v43 config cycles and confirmed byte-for-byte by the v42 ones. Present on `2.42.6` and `2.43.1`; the validator that produces the warning does not exist on `2.41.10`, where six boots produced only the two INFO lines above.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The boot logs `WARN 'server.base.url' is not a valid URL: 'http://localhost:8080'. Expected an absolute URL without a trailing slash...`, and the discovery `issuer` is `http://localhost:8080/` against the unslashed configured `issuer_uri`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL for the issuer: discovery `issuer` and the minted `iss` are both `http://localhost:8080/`, against the unslashed configured `issuer_uri`. The boot-log `'server.base.url' is not a valid URL` warning was not re-read on this build.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Every boot that carries the key, the stock `dhis.conf` included, logs `WARN 'server.base.url' is not a valid URL: 'http://localhost:8080'. Expected an absolute URL without a trailing slash...` once, and both the discovery `issuer` and the minted token's `iss` are `http://localhost:8080/` against the unslashed configured `issuer_uri`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Every boot carrying the key, stock included, logs `WARN 'server.base.url' is not a valid URL: 'http://localhost:8080'. Expected an absolute URL without a trailing slash...` for the unslashed value in `dhis.conf`, the discovery `issuer` is `http://localhost:8080/`, and a PKCE token minted by `examples/client/oidc_login.py` carries `iss: http://localhost:8080/` against the unslashed `issuer_uri`.

**Repro:**

```bash
# dhis.conf carries:
#   server.base.url = http://localhost:8080
#   oidc.provider.dhis2.issuer_uri = http://localhost:8080
docker logs dhis2 2>&1 | grep -i 'base.url'
# -> * WARN 'server.base.url' is not a valid URL: 'http://localhost:8080'. Expected an absolute URL
#      without a trailing slash, for example: 'https://dhis2.example.org/dhis'. This value is
#      important: features including password recovery, OIDC/OAuth2 redirects, notification emails,
#      and interpretation sharing will not work correctly without it. See the 'Server base URL'
#      section in the dhis.conf reference documentation. (ConfigurationPopulator.java [main])

curl -s http://localhost:8080/.well-known/openid-configuration | jq -r .issuer
# -> http://localhost:8080/            trailing slash, against the unslashed issuer_uri

# and the minted token's payload:
# {"sub":"admin","aud":"dhis2w-local","scope":["ALL"],"iss":"http://localhost:8080/", ...}

# On 2.41.10 the same grep over every boot returns only:
# * INFO Executing startup routine [5 of 8, runlevel 12]: ConfigurationPopulator
# * INFO Encryption is available (ConfigurationPopulator.java [main])
```

**Expected:** either the value is accepted silently, or the message names what is actually wrong
with it. And the `iss` the authorization server stamps matches the `issuer_uri` an operator
configured, character for character.

**Actual:** a WARN whose own stated rule the value satisfies, and an `iss` that differs from
`issuer_uri` by a trailing slash on the same instance.

**Impact:** an operator reading the log changes a correct value, or ignores a warning class
entirely. The slash is more than cosmetic: it is the nearest visible candidate for the
`Invalid mapping claim` refusal in #4h, and spelling `issuer_uri` with the slash to match does not
resolve that refusal either, so a reader is left unable to tell whether the slash matters.

**Workaround in this repo:** none. `infra/v{41,42,43}/dhis.conf` keeps the unslashed form, which is
what the message asks for; the WARN is accepted as noise on v42 and v43.

**How to know it's fixed:** a boot with `server.base.url = http://localhost:8080` logs no WARN, and
the discovery document's `issuer` is byte-identical to the configured `issuer_uri`.

---

### 134. 2.42.7, 2.43.2 and 2.44 refuse `ALL` as an OAuth2 client scope, require PKCE on every registered client, and report the scope refusal as a missing required property

**Observed on:** `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01, `2.43.2` rev `13927ae`
(local stack), 2026-10-06, and `2.42.7` rev `633b694` (local stack), 2026-10-27. Not on `2.43.1` or
`2.42.6`, which register `scopes: "ALL"`.

**Status (2026-10-01):** new. 2.44-only: 2.43.1 and 2.42.6 register `ALL` and accept a client

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** NEW. 2.43.2 applies both rules. `POST /api/oAuth2Clients` with `"scopes":"ALL"` answers ``409 E1004 "Missing required property `Invalid scope: 'ALL'. Allowed scopes are: email, openid, profile, username.`"``; a client whose `clientSettings` string sets `settings.client.require-proof-key` to `false` answers ``409 "Missing required property `PKCE cannot be disabled: settings.client.require-proof-key must be true.`"``; a client posted without `clientSettings`, or with `clientSettings` as a JSON object, is stored with `require-proof-key: true`; `/oauth2/authorize` without `code_challenge` redirects with `error=invalid_request`, and with `scope=ALL` redirects with `error=invalid_scope` while `scope=openid` reaches `/login/`. `2.43.1` and `2.42.6` register `ALL`.
without PKCE.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. `scopes: "ALL"` answers ``409 E1004 "Missing required property `Invalid scope: 'ALL'. Allowed scopes are: email, openid, profile, username.`"``, and a JSON-string `clientSettings` with `require-proof-key: false` answers ``409 E1004 "Missing required property `PKCE cannot be disabled: settings.client.require-proof-key must be true.`"``. Two siblings: `client_credentials` among the grant types answers ``409 E1004 "Missing required property `Invalid authorization grant type: client_credentials. Only authorization_code and refresh_token are allowed.`"`` while a client with no grant types at all answers `201` (and then breaks the authorization server, #96); and `clientSettings` sent as a JSON object instead of a string answers `201` and is stored as the defaults (`require-proof-key: true`) without a word. `/oauth2/authorize` with `scope=ALL` redirects with `error=invalid_scope`, and without `code_challenge` with `error=invalid_request`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, now on v42 too: a patch release changes the rule inside the v42 major, as 2.43.2 did inside v43. `POST /api/oAuth2Clients` with `"scopes":"ALL"` answers ``409 E1004 "Missing required property `Invalid scope: 'ALL'. Allowed scopes are: email, openid, profile, username.`"``; a JSON-string `clientSettings` with `require-proof-key: false` answers ``409 E1004 "Missing required property `PKCE cannot be disabled: ...`"``; `client_credentials` answers ``409 E1004 "... Only authorization_code and refresh_token are allowed."``; `clientSettings` as a JSON object, or absent, is stored as the defaults (`require-proof-key: true`) with 201. `/oauth2/authorize` with `scope=ALL` redirects `error=invalid_scope`, without `code_challenge` `error=invalid_request`, and `scope=openid` with PKCE reaches `/dhis-web-login/`. Two siblings found on this release. The same `ALL` body sent through `POST /api/metadata` on play `stable-2-42-7` carries the identical sentence under `E4000`, as an `errorProperties` entry, rather than under `E1004`: one rule, two error codes depending on the endpoint. And `"scopes":["ALL"]` posted as a JSON array answers `201`, because the array is dropped before the check runs (#117); the client is stored with no scopes and no grant types and then breaks the authorization server (#96). The title and Observed on now name 2.42.7.

```bash
curl -s -u admin:district -X POST http://localhost:8080/api/oAuth2Clients -H 'Content-Type: application/json' \
  -d '{"name":"x","clientId":"x","clientSecret":"x","clientAuthenticationMethods":["client_secret_basic"],"authorizationGrantTypes":["authorization_code"],"redirectUris":["http://localhost:8765"],"scopes":["ALL"]}'
# 2.42.7 -> 201; read-back {"clientId":"x", ...} with no scopes and no authorizationGrantTypes
```

**Repro:**

```bash
U=http://localhost:8080; H='Content-Type: application/json'

# 1. ALL is refused, under a "missing required property" message.
curl -s -u admin:district -X POST "$U/api/oAuth2Clients" -H "$H" \
  -d '{"name":"x","clientId":"x","clientSecret":"x","clientAuthenticationMethods":"client_secret_basic","authorizationGrantTypes":"authorization_code","redirectUris":"http://localhost:8765","scopes":"ALL"}'
# 409 {"errorCode":"E1004","message":"Missing required property `Invalid scope: 'ALL'. Allowed scopes are: email, openid, profile, username.`"}

# 2. PKCE cannot be switched off.
curl -s -u admin:district -X POST "$U/api/oAuth2Clients" -H "$H" \
  -d '{"name":"y","clientId":"y","clientSecret":"y","clientAuthenticationMethods":"client_secret_basic","authorizationGrantTypes":"authorization_code","redirectUris":"http://localhost:8765","scopes":"openid","clientSettings":{"settings.client.require-proof-key":false}}'
# refused: "PKCE cannot be disabled"

# 3. The authorization endpoint refuses the scope as well.
curl -si "$U/oauth2/authorize?response_type=code&client_id=<registered>&redirect_uri=http://localhost:8765&scope=ALL&code_challenge=x&code_challenge_method=S256" \
  | grep -i '^location'
# Location: http://localhost:8765?error=invalid_scope      (scope=openid reaches /login/)
```

**Expected:** a value outside the allowed set is reported as an invalid value of `scopes`, with an
error code that says so, and the allowed scope list and the PKCE requirement are announced in the
release notes. Narrowing the scopes to the four OpenID ones and making PKCE mandatory are
reasonable choices in themselves.

**Actual:** `ALL` is refused, PKCE is mandatory, and the scope refusal is the `E4000`-style
"Missing required property" template with the validator's sentence pasted in as the property name,
under `E1004`.

**Impact:** a registration payload or an authorization request written for 2.41 to 2.43.1 with `ALL`
fails on 2.42.7, 2.43.2 and 2.44, patch releases changing the rule inside one major, and a client that cannot do PKCE cannot be registered at all. A caller that parses
the refusal reads a property called `Invalid scope: 'ALL'. ...`.

**Workaround in this repo:** `packages/dhis2w-client/src/dhis2w_client/v{42,43,44}/oauth2_payload.py`
register the four OpenID scopes (`openid`, `email`, `profile`, `username`) and always set
`settings.client.require-proof-key`; `infra/scripts/_seed_auth_oauth2.py` requests `openid` on v42,
v43 and v44; the v43 and v44 CLI trees default to `--scope openid`.

**How to know it's fixed:** the refusal of `ALL` names `scopes` as an invalid value under an
`E4xxx` code of its own, and the release notes list the allowed scopes and the PKCE requirement.

---

### 154. `POST /api/apiToken` drops a supplied `id` and `name` without a word

Every other metadata create in the 2026-10-27 retest honoured a caller-supplied UID. The personal
access token create answers 201 with a generated UID instead, and reads back with `name: null`,
although `ApiToken` declares both `id` and `name`.

**Observed on:** `2.42.7` rev `633b694` (local stack), 2026-10-27. Not run on other releases.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 OpenAPI retest while it probed #51.

**Repro:**

```bash
curl -s -u admin:district -X POST -H 'Content-Type: application/json' http://localhost:8080/api/apiToken \
  -d '{"id":"W42AToken01","name":"W42A token","type":"PERSONAL_ACCESS_TOKEN_V2","expire":null}'
# 201 ... "uid":"tlqL1ZQONaN"      a generated UID, not W42AToken01
curl -s -u admin:district 'http://localhost:8080/api/apiToken/tlqL1ZQONaN?fields=:owner'
# ... "name":null ...
```

**Expected:** the token is stored under the supplied `id` with the supplied `name`, as every other
identifiable object is, or the create refuses the two fields by name if a token must not carry
them.

**Actual:** both are dropped and the create answers 201, so the caller learns the UID only from the
response and cannot label the token.

**Impact:** a provisioning script cannot pre-assign a token UID (to make a re-run idempotent) or name
a token, and nothing tells it so. Possibly deliberate for credentials, in which case a refusal would
say it.

**Workaround in this repo:** none needed: `d2w dev pat create` (`dhis2w_core.pat_registration.register_pat`)
supplies neither and reads the UID from the create response.

**How to know it's fixed:** the create answers with `"uid":"W42AToken01"` and the read-back carries the name, or the create refuses `id` and `name`.

---

## Server configuration (dhis.conf) and audit

**Summary.** Audit behaviour is set only in `dhis.conf`, and a blank or absent audit key silently means audit-enabled defaults rather than off. No API endpoint reports the active audit posture, so a security review cannot verify it remotely, and the tracked entity audit read answers 500 with a raw NullPointerException when its scope parameter is missing. An operator who believes audit is disabled can be writing audit rows, and no client can check. #54 documents the upstream default rather than a defect, and is kept beside #3 because a report on one needs the other.

**Versions affected:** 2.41.10 (3 of 5), 2.42.7 (4 of 5), 2.43.2 (5 of 5), 2.44-SNAPSHOT `c48aedc` (2 of 5). Not retested or inconclusive: 2 on 2.41.10, 1 on 2.42.7, 3 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#3](#3-blank-auditmetadata--audittracker--auditaggregate-in-dhisconf-silently-fall-back-to-audit-enabled-defaults), [#53](#53-the-audit-posture-lives-only-in-dhisconf-and-is-exposed-by-no-api-endpoint-so-it-cannot-be-verified-remotely), [#54](#54-dhis2-applies-create-update-delete-security-as-the-default-matrix-when-a-scope-key-is-absent-or-empty), [#137](#137-get-apiauditstrackedentity-answers-500-with-a-raw-nullpointerexception-message-when-trackedentities-is-absent-and-ignores-page--pagesize--paging-when-it-is-present), [#159](#159-2432-cannot-boot-with-the-aggregate-changelog-on-once-a-database-has-run-with-it-off-the-startup-toggle-names-a-trigger-function-a-2432-migration-dropped).

### 3. Blank `audit.metadata` / `audit.tracker` / `audit.aggregate` in `dhis.conf` silently fall back to audit-enabled defaults

**Observed on:** DHIS2 `2.42.4`.

**Status per major (local stacks, 2026-09-07):** the premise holds and the blocking object differs. With every audit and changelog key removed from `dhis.conf` (the entry's "blanked out" state, restart included), `2.41.9.1` and `2.42.6.0` write `DataValueAudit` rows for an update and a DELETE-strategy import (`GET /api/audits/dataValue?de=...` lists `UPDATE` and `DELETE`); the data element then answers `409 E4030` naming `DataValueAudit` on `2.42.6.0` (the entry's wording) and `DataValue` on `2.41.9.1` (the #2 tombstone blocks first). With only the three matrix keys left blank beside `audit.database = off`, `changelog.aggregate = off` and the other switches this repo sets, no audit row is written on either, so "blank" and "absent" are not the same state. The `2.43.1.0` run is in the final pass below.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, with the data element inside a data set so the value is accepted: with every audit and changelog key removed, `/api/audits/dataValue` lists `CREATE`, `UPDATE` and `DELETE` after one create, one update and one DELETE-strategy import, and `DELETE /api/dataElements/{uid}` answers `409 E4030` naming `DataValueChangelog` (the object was `DataValueAudit` on 2.42.6.0 and `DataValue` on 2.41.9.1).

**Status (2026-09-11):** STILL on all three, and the blocking class is per-major. With every audit and changelog key removed from `dhis.conf`, `2.43.1` captures `CREATE`, `UPDATE` and `DELETE` (3 rows) while `2.42.6` and `2.41.10` capture only `UPDATE` and `DELETE` (2 rows); the data element delete then names `DataValueChangelog` on `2.43.1`, `DataValueAudit` on `2.42.6`, and on `2.41.10` `DataValue` first (the #2 tombstone blocks ahead of the audit row) with `DataValueAudit` only once the tombstone is cleared. Blank matrix keys beside `audit.database = off` still write nothing on any major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. The repro needs blank `audit.*` keys in `dhis.conf` and a restart; with the committed `DISABLED` block, `/api/audits/dataValue` records no rows for a create, an update and a DELETE-strategy import.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED, unchanged from rev `b732899`. With the committed `DISABLED` block, `/api/audits/dataValue` records no rows for a create, an update and a DELETE-strategy import.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. Only the three matrix keys blank and no other audit or changelog key: one create, one update and one DELETE-strategy import write `UPDATE` and `DELETE` to `/api/audits/dataValue`, and the data element delete answers `409 E4030` naming `DataValueAudit`. The same blank keys beside this repository's `changelog.aggregate = off` write nothing, and the delete names `DataValue` (the #2 tombstone). The boot log shows which key decides: every import logs `Skip audit: true` with `changelog.aggregate = off` and `Skip audit: false` without it.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, with a changed mechanism. On a fresh empty database with only the three matrix keys present and blank, one create, one update and one DELETE-strategy import write `CREATE`, `UPDATE` and `DELETE` to `/api/audits/dataValue` and the data element delete answers `409 E4030` naming `DataValueChangelog`. The `audit.aggregate` matrix has no effect on 2.43.2: the same three rows and the same 409 come back with `audit.aggregate = DISABLED` once `changelog.aggregate = off` is removed, and blank keys beside `changelog.aggregate = off` write nothing (`409 DataValue`). The rows are written by the `trg_datavalue_audit` database trigger (`log_datavalue_audit_v2`), which `changelog.aggregate` installs or drops at startup, so steps 4 and 5 below (`DISABLED` turns it off) do not hold for the aggregate scope on 2.43.2: there the switch is `changelog.aggregate = off`. On the seeded database the blank-only and no-key variants did not boot at all (#159). The comment in `infra/v{41,42,43,44}/dhis.conf` now says that `changelog.aggregate = off` is the switch for this scope on 2.43.

**Repro:**

1. Put the following in `dhis.conf` (blank right-hand side):
   ```properties
   audit.metadata =
   audit.tracker =
   audit.aggregate =
   ```
2. Restart DHIS2.
3. Write a data value via `/api/dataValueSets`, then try to delete the
   referenced `DataElement`:
   ```
   DELETE /api/dataElements/<DE>
   -> 409  errorCode E4030
   -> "Object could not be deleted because it is associated with another object: DataValueAudit"
   ```
   A `DataValueAudit` row was written, even though the caller had blanked
   out every `audit.*` key.

4. Now change `dhis.conf` to explicit sentinel values and restart:
   ```properties
   audit.metadata = DISABLED
   audit.tracker = DISABLED
   audit.aggregate = DISABLED
   ```
5. Repeat step 3. The 409 now refers to `DataValue` (not `DataValueAudit`)
   — i.e. the audit writer is genuinely off.

**Expected:** Blank keys in `dhis.conf` either (a) mean "empty audit scope
= log nothing", which is the intuitive reading, or (b) cause DHIS2 to
refuse to start with a clear error ("audit.metadata is set but empty;
valid values are ..."). Silently falling back to a code-default that
enables audits is the worst of both worlds — the operator *thought* they
had turned auditing off.

**Actual:** Blank RHS is parsed as "use the code default", which for
`AuditMatrix` is `CREATE;UPDATE;DELETE`. No log message indicates the
fallback happened.

**Impact:** Anyone disabling DHIS2 auditing for a dev stack (to work
around bug #2 above, for instance) has to know that `key =` is not
equivalent to `key = <empty scope>`. This is not documented in the
`dhis.conf` template shipped with DHIS2.

**Workaround in this repo:** `infra/v{41,42,43,44}/dhis.conf` uses explicit
`audit.metadata = DISABLED` (and the matching tracker + aggregate keys)
beside `changelog.aggregate = off` and `changelog.tracker = off`; on 2.42.7
and 2.43.2 the changelog key is what keeps aggregate rows out. The file has a
comment pointing at this entry.

**Relevant DHIS2 source-side pointer:** `org.hisp.dhis.audit.AuditMatrix`
parses the semicolon-separated scope list. Suggested fix: treat an empty
string as "no scopes" instead of delegating to the class-level default.

**How to know it's fixed:** Step 3 of the repro — after restart with blank
keys — DE deletion does NOT 409 with `associated with another object:
DataValueAudit`.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_3_live_verifier`

---

### 53. The audit posture lives only in `dhis.conf` and is exposed by no API endpoint, so it cannot be verified remotely

**Observed on:** DHIS2 `2.41` / `2.42` / `2.43` (the `AUDIT_*` `ConfigurationKey` enum is shared across majors).

**Status (2026-09-07):** unchanged on `2.41.9.1`, `2.42.6.0` and `2.43.1.0`: no API endpoint reports the audit matrices; the only remote signal is whether `/api/audits/*` accumulates rows, which today's cycles used as the probe (#3, #54).

**Status (2026-09-11):** STILL on all three: no `audit*` key appears on `/api/system/info`, `/api/systemSettings` or `/api/configuration` on any major, and the OpenAPI documents declare reads of audit rows, not the posture. One drift worth recording: `/api/audits/trackedEntityDataValue` answers 200 on all three v41 channels where `2.42.6` answers 404; `/api/audits/enrollment` is 404 everywhere. The posture itself stays unverifiable remotely on every major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. No `audit*` key appears on `/api/system/info`, `/api/configuration` or `/api/systemSettings`, and the document's audit paths (`/api/audits/dataApproval`, `/dataValue`, `/files/{uid}`, `/trackedEntity`) read rows, not the posture. `/api/audits/trackedEntityDataValue`, `/enrollment` and `/trackedEntityAttributeValue` answer 404, and `/api/audits/trackedEntity` without parameters answers 500 (#137).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. No `audit*` key appears on `/api/system/info`, `/api/configuration` or `/api/systemSettings`. `/api/audits/trackedEntityDataValue`, `/enrollment` and `/trackedEntityAttributeValue` answer 404, `/api/audits/dataValue` 200, and `/api/audits/trackedEntity` without parameters 500 (#137). The posture is also not what `dhis.conf` says: tracked entity reads write `SEARCH` rows with `audit.tracker = DISABLED` (#137), and the aggregate rows follow `changelog.aggregate`, not the matrix (#3).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. No `audit*` key appears on `/api/system/info`, `/api/configuration` or `/api/systemSettings`, locally or on play, and the OpenAPI document's audit paths (`/api/audits/dataApproval`, `/dataValue`, `/files/{uid}`, `/trackedEntity`) read rows, not the posture. `/api/audits/trackedEntityDataValue`, `/enrollment` and `/trackedEntityAttributeValue` answer 404 and unscoped `/api/audits/trackedEntity` answers 500 (#137), on both.

**Repro:**

```bash
# The audit configuration keys live only in dhis.conf:
#   audit.logger (default on), audit.database (default off),
#   audit.metadata / audit.aggregate / audit.tracker / audit.api (default empty),
#   system.audit.enabled (default on).
# None of these appear on any API endpoint:

GET /api/system/info        # carries no audit.* field
GET /api/configuration      # systemId / feedbackRecipients / etc; no audit.* keys
GET /api/systemSettings     # @Confidential keys filtered server-side; audit.* keys are not settings at all
```

**Expected:** a read-only audit-posture endpoint (or `system.audit.enabled` plus the four scope matrices surfaced on `/api/system/info` for a superuser) so a remote security audit can confirm whether auditing is enabled and adequately scoped.

**Actual:** the entire audit posture is a `dhis.conf` concern parsed at startup by `org.hisp.dhis.external.conf.ConfigurationKey` and `org.hisp.dhis.artemis.audit.configuration.AuditMatrixConfigurer` (the matrix string is a semicolon-separated list of `AuditType` names; a blank string or the literal `DISABLED` disables the scope). There is no controller route that returns any of it. A remote scanner cannot observe the audit posture at all.

**Impact:** the audit-config security check cannot read the audit posture over the API on any version. Its API-first result is therefore an INFO that the posture is not API-readable; explicitly NOT a claim that auditing is off. Evaluating the real posture requires the operator to hand the scanner a local copy of `dhis.conf`.

**Workaround in this repo:** the audit-config check takes an explicit `--dhis-conf <path>` (env `DHIS2_CONF_LOCATION`) pointed at a local COPY of the server's `dhis.conf`. The parser in [`dhis2w_security/core/dhisconf.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/dhisconf.py) retains only the `audit.*` keys plus a set/not-set flag for confidential keys (it physically cannot hold a secret value), and [`dhis2w_security/core/audit_config.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/audit_config.py) evaluates the posture. Without the flag the check states the posture is not API-readable.

**How to know it's fixed:** a DHIS2 endpoint returns `system.audit.enabled` and the four scope matrices (at least for a superuser), at which point the check can read the posture over the wire and the `--dhis-conf` flag becomes optional.

**Verifier:** none (the posture is not API-observable; covered by `packages/dhis2w-core/tests/security/test_security_audit_config.py`).

**Related:** DHIS2_ISSUES.md #3 (blank `audit.*` matrices fall back to audit-enabled defaults). See also DHIS2_ISSUES.md #54.

---

### 54. DHIS2 applies `{CREATE, UPDATE, DELETE, SECURITY}` as the default matrix when a scope key is absent or empty

**Observed on:** DHIS2 `2.41` / `2.42` / `2.43` (the behavior is in `AuditMatrixConfigurer.java`, shared across majors).

**Status per major (local stacks, 2026-09-07):** confirmed on `2.41.9.1` and `2.42.6.0`: a `dhis.conf` with no `audit.*` matrix key at all captures `UPDATE` and `DELETE` on the aggregate scope (`/api/audits/dataValue` lists both after one update and one delete).

**Status (2026-09-11):** STILL on all three: with no matrix key present at all, `2.43.1` captures `CREATE`, `UPDATE` and `DELETE` (3 rows) and `2.42.6` and `2.41.10` capture `UPDATE` and `DELETE` (2 rows). The blank-key half captured nothing on any major while `changelog.aggregate = off` stays, so a blank matrix alone does not turn the aggregate scope back on in this repository's configuration.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. The running v44 `dhis.conf` sets `audit.metadata`, `audit.tracker` and `audit.aggregate` explicitly to `DISABLED`, so the absent or empty key default needs a `dhis.conf` change and a restart this sweep does not make.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED. The running `dhis.conf` sets the aggregate scope to `DISABLED`, so the absent or empty key default needs a config change and a restart. What the running stack shows is the disabled scope: after a create, an update and a delete of one aggregate value, `GET /api/audits/dataValue` answers 200 with `total: 0` for the tuple and for the whole table.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. With no `audit.*` or `changelog.*` key, the aggregate scope captures `UPDATE` and `DELETE` (2 rows, no `CREATE`) and the data element delete answers `409 E4030 DataValueAudit`. The blank-key half was tested without `changelog.aggregate = off` beside it and captures the same 2 rows, so a blank matrix and an absent one give the same default, as `AuditMatrixConfigurer` says.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1 in what is captured. With no `audit.*` or `changelog.*` key (fresh empty database), the aggregate scope captures `CREATE`, `UPDATE` and `DELETE` (3 rows) and the data element delete answers `409 E4030 DataValueChangelog`; blank keys give the same 3 rows. For the aggregate scope the default comes from `changelog.aggregate` (on by default, it installs the trigger), not from `AuditMatrixConfigurer`: an explicit `audit.aggregate = DISABLED` with the changelog at its default captures the same 3 rows (#3). On a database that once ran with `changelog.aggregate = off`, leaving the key at its default does not boot (#159).

**Repro:** deploy a DHIS2 instance with NO `audit.*` matrix keys in `dhis.conf`. Query any audited object. The audit log captures CREATE/UPDATE/DELETE/SECURITY events on every scope, despite the absence of any explicit matrix configuration.

**Expected (naive reading):** an absent or empty `audit.metadata` / `audit.aggregate` / `audit.tracker` / `audit.api` key means the scope is unconfigured, i.e. no types are captured.

**Actual:** `AuditMatrixConfigurer.configure()` checks `StringUtils.isEmpty(config.getProperty(confKey.get()))` (line 91); when the key is absent OR its value is the empty string, it calls `matrix.put(scope, DEFAULT_AUDIT_CONFIGURATION)` (line 94). `DEFAULT_AUDIT_CONFIGURATION` is `EnumSet.of(CREATE, UPDATE, DELETE, SECURITY)`. A scope only deviates from this default when an explicit non-empty matrix string is set. The literal `DISABLED` token is supported (documented in `parseAuditTypes` ~line 112) and produces an empty type set, but any other unrecognised token throws `IllegalArgumentException` at boot.

**Impact:** a security scanner that treats a blank/absent matrix as "no types captured" produces a FALSE POSITIVE on every freshly-deployed DHIS2 instance. The correct model is: absent or empty = DHIS2 forensic default = {CREATE, UPDATE, DELETE, SECURITY} = audited. Only an EXPLICIT non-empty matrix that omits one or more of those four types is narrower than the default.

**Workaround in this repo:** `AuditScopeMatrix.explicit` tracks whether the key was present with a non-empty value. When `explicit=False`, `audit_types` is set to `_DEFAULT_AUDIT_TYPES` (the four forensic types). The `audit-scope-narrowly-scoped` finding fires only when `explicit=True` and the parsed type set omits one or more forensic types. See [`dhis2w_security/core/dhisconf.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/dhisconf.py) (`_scope_matrix`) and `audit_config.py` (`_narrowly_scoped`).

**Source reference:** `dhis-support/dhis-support-artemis/src/main/java/org/hisp/dhis/artemis/audit/configuration/AuditMatrixConfigurer.java`, `configure()` method, lines 84-101.

**How to know it's resolved:** not a DHIS2 bug; expected behavior. This entry documents the non-obvious upstream semantic so the scanner model stays correct.

**Verifier:** `packages/dhis2w-core/tests/security/test_security_audit_config.py::test_default_config_posture_has_no_medium`.

**Related:** DHIS2_ISSUES.md #53 (audit posture not API-readable), DHIS2_ISSUES.md #3 (blank matrices fall back to defaults).

---

### 137. `GET /api/audits/trackedEntity` answers 500 with a raw NullPointerException message when `trackedEntities` is absent, and ignores `page` / `pageSize` / `paging` when it is present

**Observed on:** `2.42.6` rev `dd8bdbb` (play `stable-2-42-6`), `2.43.1` rev `9cbfbf3` (play
`stable-2-43-1`) and `2.44-SNAPSHOT` rev `b732899` (local stack and play `dev`), 2026-10-01. The
v41 channels were not probed.

**Status (2026-10-01):** new. Reproduced read-only on `2.42.6`, `2.43.1` and 2.44 (both halves);
first seen in the 2.44 sweep and filed here under the earliest major it was reproduced on.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. The unscoped read answers `500` with `Cannot invoke "java.util.Collection.stream()" because "uids" is null`, locally and on play `dev` rev `1de7caa`. The scoped read `trackedEntities=Mlkl1bMScR3&pageSize=1&paging=true` returns all 9 rows with no `pager` key, and `page=2` returns the same 9. A tracker list and a GET by UID each wrote a `SEARCH` row (9 to 11) although `audit.tracker = DISABLED` and `tracker.audit.persist = off`. On play `dev` the entity `PQfMcpmXeFE` now has no audit rows, so play shows only the 500 half.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, locally and on play `stable-2-42-7`. The unscoped read answers `500` with `Cannot invoke "java.util.Collection.stream()" because "uids" is null`. `trackedEntities=w9wDBv99aRt&pageSize=1&paging=true` returns all 10 rows with no `pager`, and `page=2` returns the same 10 (play `PQfMcpmXeFE`: 32 rows, no pager). `paging=false` returns the rows with a `pager` (`total 10, pageSize 50`), so the pager appears only when paging is turned off. Each GET by UID and each list wrote one `SEARCH` row (10 to 15 over five reads), with `audit.tracker = DISABLED` and `tracker.audit.persist = off` and with no audit keys at all: the read audit ignores `audit.tracker`. The Person type has `allowAuditLog: true`, the likely switch; it was not toggled because it is a shared seed object.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, locally and on play `2.43` (2.43.2). The unscoped read answers `500` with `Cannot invoke "java.util.Collection.stream()" because "uids" is null`. `trackedEntities=w9wDBv99aRt&pageSize=1&paging=true` returns all 9 rows with no `pager`, `page=2` the same 9 (play `PQfMcpmXeFE`: 17 rows, no pager); `paging=false` returns a `pager` (`total 9, pageSize 50`), as on 2.42.7. A GET by UID and a tracker list each wrote one `SEARCH` row (9 to 11) with `audit.tracker = DISABLED`, `tracker.audit.persist = off` and `changelog.tracker = off`; the Person type has `allowAuditLog: true` (not toggled, shared seed object).

**Repro:**

```bash
U=https://play.im.dhis2.org/stable-2-43-1

# 1. No UID scope: a Java NPE message under 500.
curl -s -u admin:district "$U/api/audits/trackedEntity?pageSize=1"
# {"httpStatus":"Internal Server Error","httpStatusCode":500,"status":"ERROR",
#  "message":"Cannot invoke \"java.util.Collection.stream()\" because \"uids\" is null"}

# 2. With a UID scope: every row comes back, with no pager.
curl -s -u admin:district "$U/api/audits/trackedEntity?trackedEntities=PQfMcpmXeFE&pageSize=1&paging=true" \
  | jq -c '{n: (.trackedEntityAudits | length), pager}'
# 2.43.1 -> {"n":9,"pager":null}   2.42.6 -> {"n":8,"pager":null}   2.44 play dev -> {"n":4,"pager":null}

# The 2.44 document marks every parameter of the path optional, trackedEntities included:
curl -s -u admin:district "https://play.im.dhis2.org/dev/api/openapi/openapi.json" \
  | jq -c '.paths["/api/audits/trackedEntity"].get.parameters | map({name, required})'
```

**Expected:** without `trackedEntities`, either 200 with every audit row the caller may read or a
400 naming `trackedEntities` as required. With it, one page of rows plus a `pager`, as the declared
`page` / `pageSize` / `paging` parameters promise.

**Actual:** the unscoped read is a 500 carrying a NullPointerException message, and the scoped read
returns every row for the entity, unpaged and without a `pager` key.

**Impact:** an audit browser that lists tracked-entity audits without a UID scope crashes the
request, and a paged client either takes everything or loops. The row count per entity only grows:
reads write `SEARCH` and `READ` rows of their own. On the local 2.44 stack those rows were written
although its `dhis.conf` sets `audit.tracker = DISABLED` and `tracker.audit.persist = off`; which
key governs read auditing is unconfirmed (it bears on #3 and #54).

**Workaround in this repo:** none; nothing in this workspace reads `/api/audits/trackedEntity`.

**How to know it's fixed:** the unscoped read answers 200 or a 400 naming `trackedEntities`, and
`pageSize=1&paging=true` returns one row and a `pager`.

---

### 159. 2.43.2 cannot boot with the aggregate changelog on once a database has run with it off: the startup toggle names a trigger function a 2.43.2 migration dropped

`changelog.aggregate` (on by default) makes the startup routine `DataValueChangelogToggle` create
the `trg_datavalue_audit` trigger on `datavalue` when it is missing, pointing it at
`log_datavalue_audit()`. The 2.43.2 migration `V2_43_68__fix_datavalueaudit_sequence.sql` (in
`dhis-support-db-migration-2.43.2.jar`, DHIS2-22034 / DHIS2-22059) creates
`log_datavalue_audit_v2()`, repoints the trigger to it and drops `log_datavalue_audit()`. On a fresh
install the trigger exists after the migration, so the toggle's `IF NOT EXISTS` skips. On a database
that ran with `changelog.aggregate = off` the trigger is absent, and turning the
changelog back on makes it recreate the trigger with the function that no longer exists: the
context fails to start and the instance serves nothing.

**Observed on:** `dhis2/core:2.43.2.0` (rev `13927ae`), local stack restored from the committed v43
dump (taken with `changelog.aggregate = off`), 2026-10-27. Fresh empty databases boot with every
variant. Not tried on other releases.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NEW, found by the v43 `dhis.conf` batch: on the seeded database every `dhis.conf` that leaves `changelog.aggregate` at its default failed context startup, so the #3 and #54 variants with the changelog on had to run on fresh empty databases.

**Repro:**

```bash
# On a 2.43.2 database that has run with changelog.aggregate = off:
docker exec infra-postgresql-1 psql -U dhis -d dhis -Atc "select proname from pg_proc where proname like 'log_datavalue_audit%'"
# log_datavalue_audit_v2
docker exec infra-postgresql-1 psql -U dhis -d dhis -Atc "select tgname from pg_trigger where tgname='trg_datavalue_audit'"
# (none)
# Restart with the line `changelog.aggregate = off` removed from dhis.conf; the log shows:
#   INFO  Executing startup routine [6 of 9, runlevel 13]: DataValueChangelogToggle
#   ERROR org.springframework.jdbc.BadSqlGrammarException: StatementCallback; bad SQL grammar [DO $$
#     BEGIN IF NOT EXISTS (SELECT 1 FROM pg_trigger WHERE tgname = 'trg_datavalue_audit' AND tgrelid = to_regclass('datavalue'))
#     THEN CREATE TRIGGER trg_datavalue_audit AFTER INSERT OR UPDATE ON datavalue FOR EACH ROW EXECUTE FUNCTION log_datavalue_audit(); END IF; END; $$]
#   Caused by: org.postgresql.util.PSQLException: ERROR: function log_datavalue_audit() does not exist
#   SEVERE Context [] startup failed due to previous errors
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district http://localhost:8080/api/me
# 404, for good
```

**Expected:** the toggle creates the trigger with the function the migrations installed
(`log_datavalue_audit_v2()`), so the documented changelog switch works in both directions.

**Actual:** the toggle still names `log_datavalue_audit()`, which 2.43.2 drops, and the whole
context fails to start.

**Impact:** any 2.43.2 instance that ever ran with `changelog.aggregate = off` cannot turn the
aggregate changelog back on without hand-written SQL, and the attempt takes the instance down. An
operator who turns auditing back on for a review loses the server instead.

**Workaround in this repo:** none in code. `infra/v{41,42,43,44}/dhis.conf` keep
`changelog.aggregate = off`, so the stacks never take the failing path; a 2.43.2 test that needs the
changelog on has to run on a fresh empty database.

**DHIS2 source pointer:** startup routine `DataValueChangelogToggle`; migration
`V2_43_68__fix_datavalueaudit_sequence.sql`.

**How to know it's fixed:** the restart above boots and `/api/me` answers 200, with
`trg_datavalue_audit` pointing at `log_datavalue_audit_v2()`.

---

## Security headers and CORS

**Summary.** A stock instance never emits the cross-origin isolation headers (COOP, COEP, CORP), HSTS depends on the proxy in front of DHIS2, the Content-Security-Policy is observable only on the wire, and the CORS origin list moved out of the system settings to its own configuration endpoint. A security scanner has no API that states the header posture and must infer it from responses, which differ by deployment. #55 documents a deliberate upstream default rather than a defect; the request is for a stated posture, not a changed one.

**Versions affected:** 2.41.10 (3 of 3), 2.42.7 (3 of 3), 2.43.2 (3 of 3), 2.44-SNAPSHOT `c48aedc` (3 of 3). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#55](#55-dhis2-calls-spring-securitys-defaultsdisabled-and-never-emits-coop--coep--corp-so-cross-origin-isolation-headers-are-absent-on-every-stock-instance), [#60](#60-hsts-presence-depends-on-the-proxy-in-front-of-dhis2-and-csp-state-is-observable-only-on-the-wire--where-the-header-itself-is-instance-dependent), [#61](#61-keycorswhitelist-was-removed-from-systemsettings-the-cors-origin-list-is-only-readable-from-apiconfigurationcorswhitelist).

### 55. DHIS2 calls Spring Security's `defaultsDisabled()` and never emits COOP / COEP / CORP, so cross-origin isolation headers are absent on every stock instance

**Observed on:** DHIS2 `2.41` / `2.42` / `2.43` (the header-setting code is version-uniform). Confirmed against the backend source at `dhis-2/dhis-web-api`.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three and on every play channel: no COOP, COEP or CORP header anywhere; `2.41.10` serves only `Content-Security-Policy: frame-ancestors 'self';`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The local stack serves only `Content-Security-Policy: frame-ancestors 'self';`, `X-Content-Type-Options: nosniff` and `X-XSS-Protection: 0`, and play `dev` the same plus the proxy's HSTS; no COOP, COEP or CORP header on either.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The local stack serves only `Content-Security-Policy: frame-ancestors 'self';`, `X-Content-Type-Options: nosniff` and `X-XSS-Protection: 0`; play `stable-2-42-7` the same plus the proxy's HSTS and the `corsWhitelist` origins in `frame-ancestors`. No COOP, COEP or CORP header on either.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The local stack serves only `Content-Security-Policy: frame-ancestors 'self';`, `X-Content-Type-Options: nosniff` and `X-XSS-Protection: 0`, and play `stable-2-43-2` the same plus the proxy's HSTS; no COOP, COEP or CORP header on either.

**Repro (against any instance):**

```bash
BASE=https://your-dhis2.example
curl -sI -u admin:district "$BASE/api/system/info" | grep -iE 'cross-origin-opener-policy|cross-origin-embedder-policy|cross-origin-resource-policy'
# (no output); none of the three headers are emitted.
```

**Expected (naive reading):** a hardened web application emits Cross-Origin-Opener-Policy, Cross-Origin-Embedder-Policy, and Cross-Origin-Resource-Policy as defence-in-depth against cross-origin attacks (Spectre-class side channels, cross-origin resource leaks).

**Actual:** `setHttpHeaders` starts with `http.headers().defaultsDisabled()` and re-enables only `contentTypeOptions()`, `xssProtection()`, and `httpStrictTransportSecurity()`. It never calls `crossOriginOpenerPolicy()`, `crossOriginEmbedderPolicy()`, or `crossOriginResourcePolicy()`, so a stock DHIS2 response carries none of the three headers. There is no `dhis.conf` key or system setting that turns them on; they can only be added at a fronting proxy.

**Impact:** a security scanner that emits a WARN per missing cross-origin isolation header would raise three WARNs on every default DHIS2 instance; pure noise, since DHIS2 never sets them and the absence is its designed posture, not a regression. They are defence-in-depth, not active holes.

**Workaround in this repo:** the security `transport` check aggregates the three absent headers into a SINGLE INFO finding ("Cross-origin isolation headers not configured (COOP/COEP/CORP)") listing exactly which are missing, at INFO so a default instance is not flagged at WARN for a header DHIS2 never sets. See `_cross_origin_isolation_finding` in [`dhis2w_security/core/transport.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/transport.py). The CSP grading in the same check also leaves DHIS2's stock `frame-ancestors 'self';` (a frame-only policy emitted by `CspFilter`, DHIS2_ISSUES.md #49) ungraded on its content directives, so the default policy is never flagged either.

**Source reference:** `dhis-web-api/src/main/java/org/hisp/dhis/webapi/security/config/DhisWebApiWebSecurityConfig.java`, `setHttpHeaders(HttpSecurity)`.

**How to know it's resolved:** not a DHIS2 bug; expected behaviour. This entry documents the non-obvious upstream default so the scanner does not flag a stock instance. If a future DHIS2 starts emitting some of the three by default, a missing/weak one would become a real regression and could be raised to WARN.

**Related:** DHIS2_ISSUES.md #60 (HSTS suppressed behind a proxy; CSP wire-only, default `frame-ancestors 'self';`).

---

### 60. HSTS presence depends on the proxy in front of DHIS2, and CSP state is observable only on the wire — where the header itself is instance-dependent

**Observed on:** local `2.43.1` (plain HTTP) and play `2.41.10` / `2.42.7` / `2.43.2` (HTTPS behind the play ingress). The header-setting code is version-uniform; confirmed against the backend source at `dhis-2/dhis-web-api`.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three: on play the HSTS header comes from the fronting proxy (it is present on a bogus-channel 404) and the CSP carries the eight `corsWhitelist` origins; locally `corsWhitelist` is `[]` so nothing is appended.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. On play, `strict-transport-security` is present on a 404 for a channel that does not exist, so the proxy adds it. Locally no HSTS is served, even with `X-Forwarded-Proto: https`, and no CSP or CORS system setting exists. Play's `frame-ancestors` is `'self'` plus exactly the eight `/api/configuration/corsWhitelist` origins; locally `corsWhitelist` is `[]` and the CSP is `frame-ancestors 'self';`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. On play `dev` rev `1de7caa`, `strict-transport-security` is present on a 404 for a channel that does not exist, so the proxy adds it, and `frame-ancestors` is `'self'` plus exactly the eight `/api/configuration/corsWhitelist` origins. Locally no HSTS is served, even with `X-Forwarded-Proto: https`, no CSP or CORS system setting exists, `corsWhitelist` is `[]` and the CSP is `frame-ancestors 'self';`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. On play, `strict-transport-security` is present on a 404 for a channel that does not exist, so the proxy adds it, and `stable-2-42-7`'s `frame-ancestors` is `'self'` plus exactly the eight `/api/configuration/corsWhitelist` origins. Locally no HSTS is served, even with `X-Forwarded-Proto: https`, no `keyCsp*` system setting exists, `corsWhitelist` is `[]` and the CSP is `frame-ancestors 'self';`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. On play, `strict-transport-security` is present on a 404 for a channel that does not exist, so the proxy adds it, and `frame-ancestors` is `'self'` plus exactly the eight `/api/configuration/corsWhitelist` origins. Locally no HSTS is served, even with `X-Forwarded-Proto: https`, no CSP setting exists, `corsWhitelist` is `[]` and the CSP is `frame-ancestors 'self';`.

**Repro:**

```bash
# (a) Who emits HSTS? Probe a path no DHIS2 instance handles.
curl -sI -u admin:district 'https://play.im.dhis2.org/dev-2-43/api/system/info' | grep -i strict-transport
# -> strict-transport-security: max-age=31536000; includeSubDomains
curl -sI 'https://play.im.dhis2.org/no-such-channel-xyz/api/system/info' | grep -i strict-transport
# -> the SAME header on a 404 no DHIS2 ever saw: the fronting proxy adds it, not DHIS2.

curl -sI -u admin:district http://localhost:8080/api/system/info | grep -i strict-transport   # (no output)
curl -sI -u admin:district -H 'X-Forwarded-Proto: https' http://localhost:8080/api/system/info | grep -i strict-transport
# -> still nothing: no RemoteIpValve / ForwardedHeaderFilter in a stock stack, so the
#    forwarded scheme does not make the request "secure" to Spring.

# (b) CSP state has no setting, and the header differs per instance.
curl -sg -u admin:district 'http://localhost:8080/api/systemSettings' | grep -io keyCspEnabled   # (no output)
curl -sI -u admin:district http://localhost:8080/api/system/info | grep -i content-security-policy
# -> content-security-policy: frame-ancestors 'self';
curl -sI -u admin:district 'https://play.im.dhis2.org/dev-2-43/api/system/info' | grep -i content-security-policy
# -> frame-ancestors 'self' http://localhost:8083 ... https://dhis2.stoplight.io http://localhost:3000 ...
curl -sg -u admin:district 'https://play.im.dhis2.org/dev-2-43/api/configuration/corsWhitelist'
# -> exactly the eight origins appended to frame-ancestors above
```

**Expected:** (a) an HTTPS endpoint advertises Strict-Transport-Security regardless of where TLS terminates; (b) a queryable signal for whether CSP is enabled, and a CSP header whose meaning does not depend on an unrelated setting.

**Actual:** (a) `DhisWebApiWebSecurityConfig.setHttpHeaders` wires HSTS through Spring Security's `httpStrictTransportSecurity()`, which emits the header only on requests Spring considers secure. Whether the public endpoint gets HSTS is therefore a property of the deployment, not of DHIS2: a TLS-terminating proxy that forwards plain HTTP makes DHIS2 see an insecure request and drop the header, while a proxy that adds its own HSTS puts it back on every response including ones DHIS2 never served. Neither state is readable from DHIS2. (b) CSP is governed by the confidential `dhis.conf` key `csp.enabled` (default ON); `CspFilter` emits `Content-Security-Policy` when on and `X-Frame-Options: SAMEORIGIN` when off. `DefaultDhisConfigurationProvider.getConfigurationsAsMap` masks every confidential key to `""`, so `csp.enabled` is never observable via any exposed config, and no `keyCspEnabled` system setting exists. The response header on the wire is the sole evidence — and `CspFilter` appends the `/api/configuration/corsWhitelist` origins to `frame-ancestors`, so that header is not the constant `frame-ancestors 'self';` a grader might pattern-match. An entry added to the CORS whitelist for an unrelated reason silently widens who may frame the instance.

**Impact:** a security audit cannot read CSP or HSTS posture from settings; it must read the live response headers, and it must not attribute a missing HSTS header to DHIS2 itself — the cause is the proxy in front of it, in either direction. A grader that matches the stock `frame-ancestors 'self';` string misreads every instance that has a CORS whitelist.

**Workaround in this repo:** the security `transport` check reads the scheme from the resolved base URL and the security headers off one `get_response("/api/system/info")` response, never from settings. It softens the HSTS finding to MEDIUM with a note that the fronting proxy determines the header, and treats the wire CSP header as the only CSP evidence, parsing `frame-ancestors` into a directive map rather than comparing it to a fixed string. It suppresses the anti-framing finding when a CSP `frame-ancestors` directive is present, to avoid a guaranteed false positive on default instances. See `evaluate_transport` in [`dhis2w_security/core/transport.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/transport.py) and `_run_transport` in [`dhis2w_security/v43/audit.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/audit.py).

**How to know it's fixed:** `/api/systemSettings` (or any unmasked config surface) reports CSP state, and `frame-ancestors` stops inheriting the CORS whitelist.

**Verifier:** none yet.

---

### 61. `keyCorsWhitelist` was removed from systemSettings; the CORS origin list is only readable from `/api/configuration/corsWhitelist`

A security audit that wants to flag a permissive `*` CORS origin cannot read it
from `/api/systemSettings`: the `keyCorsWhitelist` key was deleted from
`systemsetting` in migration `V2_31_1`. The origin set now lives in
`Configuration.corsWhitelist`, served by `ConfigurationController`
(`@RequestMapping("/api/configuration")`, GET `{"/corsWhitelist","/corsAllowlist"}`)
as a bare JSON array of strings, with no `@RequiresAuthority` on the GET.

**Observed on:** DHIS2 2.42 (`dhis2/core:2.42.4`, 2026-06-24); the migration
predates v41, so the same split holds on v41 and v43.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three and on every play channel: no `cors` key on `/api/systemSettings`, a bare array at `/api/configuration/corsWhitelist`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `/api/systemSettings` has no `cors` key, locally or on play `dev`. `/api/configuration/corsWhitelist` and `/corsAllowlist` answer 200 with a bare JSON array.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `/api/systemSettings` has no `cors` key, locally or on play `stable-2-42-7`; `/api/configuration/corsWhitelist` and `/corsAllowlist` answer 200 with a bare JSON array (`[]` locally, eight origins on play).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `/api/systemSettings` has no `cors` key, locally or on play; `/api/configuration/corsWhitelist` and `/corsAllowlist` answer 200 with a bare JSON array (`[]` locally, eight origins on play).

**Repro:**

```bash
# CORS is absent from systemSettings:
curl -s -u admin:district 'https://play.im.dhis2.org/dev/api/systemSettings' | grep -i cors
# (no output)
# CORS lives under configuration, returned as a bare array:
curl -s -u admin:district 'https://play.im.dhis2.org/dev/api/configuration/corsWhitelist'
# ["https://app.example.org"]
```

**Expected:** one settings read answers the full security-settings posture,
including CORS, the way it does for password policy and registration.

**Actual:** CORS is split onto a separate `/api/configuration` endpoint that
returns a bare JSON array, so a settings-only read silently misses it.

**Impact:** a settings audit must issue a second GET against
`/api/configuration/corsWhitelist` to see the wildcard origin, and the response
is a bare array (the client wraps it under a `data` key) rather than the keyed
object `/api/systemSettings` returns.

**Workaround in this repo:** `_run_settings` fetches
`/api/configuration/corsWhitelist` separately, unwraps the bare array, and wraps
it in `CorsWhitelist` before passing it to `evaluate_settings`. When the read
fails the CORS verdict is skipped (degraded with a note) while the rest of the
settings verdicts still run. See `_fetch_cors_whitelist` in
[`dhis2w_security/v43/audit.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/audit.py) and
`evaluate_settings` in
[`dhis2w_security/core/settings_audit.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/settings_audit.py).

**Verifier:** none yet.

---

## Users, organisation unit scopes and authorities

**Summary.** User scope and user metadata behave differently from what the API suggests: data capture scope is enforced as descendant-of-scope with a conflict that names neither scope nor ancestor, a scope change needs a new login on 2.42.6, `GET /api/authorities` answers 500 in an API-only container, and fields such as `passwordLastUpdated` and the two-factor state move between majors without a diagnostic. A data value set export outside the account's data scope answers 200 with nothing on 2.42.7, where tracker answers the same situation 403. A client managing users cannot rely on one shape or one refusal across releases.

**Versions affected:** 2.41.10 (4 of 6), 2.42.7 (4 of 6), 2.43.2 (2 of 6), 2.44-SNAPSHOT `c48aedc` (2 of 6). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#5](#5-organisationunits-post-inside-a-users-capture-scope-enforces-descendant-not-sibling-of-scope), [#26](#26-admin-ou-scope-is-cached-per-session--scope-changes-need-a-re-login), [#45](#45-v41-get-apiauthorities-returns-500), [#56](#56-v41-serves-passwordlastupdated-twice--flat-and-nested-under-usercredentials-v42v43-serve-only-the-flat-field), [#58](#58-v42v43-apiusers-exposes-no-2fa-state-for-other-users-admin-2fa-audit-moved-to-apiuserstwofactor-master-only), [#146](#146-v42-a-data-value-set-export-outside-the-accounts-data-scope-answers-200-with-an-empty-body).

### 5. `organisationUnits` POST inside a user's capture scope enforces DESCENDANT, not sibling-of-scope

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`), Sierra Leone seed.

The repro needs a NON-SUPERUSER. An account holding `ALL` bypasses the org-unit capture
gate entirely on 2.43.1 — the same write answers `200 SUCCESS`, `importCount.updated=1`,
and the value persists with the superuser as `storedBy`.

**Status per major (local stacks, 2026-09-07):** STILL on all three: a capture user scoped to one district cannot enter data at a sibling district's descendant, and the refusal names no ancestor. The error code differs: `E8011 "Current user cannot enter data for org unit(s)"` on `2.43.1.0` (the entry's text), `E7617 "Organisation unit ... not in hierarchy of current user"` on `2.41.9.1` and `2.42.6.0`. The check is only reached once the capture user can read the data element; with a data element the user cannot see, every unit answers `E7610 "Data element not found or not accessible"`, which would read as a false confirmation.

**Status (2026-09-11):** STILL on all three: a capture user scoped to one district cannot enter data at a sibling district's descendant, and the conflict carries only `organisationUnit` and `user`, naming neither the scope nor the ancestor. The code is per-major — `E8011` on `2.43.1`, `E7617` on `2.42.6` and `2.41.10`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A capture-only user scoped to Bo (`O6uvpzGd5pu`) writing at a sibling-of-scope organisation unit (a child of the root) gets `409` with conflict ``E8011 "Current user cannot enter data for org unit(s): `[W44GSibOu01]`"``, whose `objects` carries only `args` and names neither the account's scope nor an ancestor that would satisfy the check. `dryRun=true` and a real import answer identically, while the same payload at an in-scope Bo chiefdom answers `200 SUCCESS`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. A capture-only user scoped to Bo (`O6uvpzGd5pu`) writing at a sibling-of-scope organisation unit gets `409`, status `ERROR`, every `importCount` zero, and ``E8011 "Current user cannot enter data for org unit(s): `[W44FSibOu01]`"`` whose `objects` carries only `args`; `dryRun=true` and a real import answer the same, and the same row inside Bo answers `200 SUCCESS`.

**Status (2026-10-31):** STILL on 2.41.10 and 2.42.7, and the `E7617` conflict names no organisation unit at all: its message reads ``Organisation unit: `null` not in hierarchy of current user``. 2.43.2 answers `E8011` naming the unit.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. A capture-only user (`F_DATAVALUE_ADD`, `F_EXPORT_DATA`, `M_dhis-web-dataentry`) scoped to Bo (`O6uvpzGd5pu`) writing at a sibling-of-scope organisation unit (a child of the root) gets `409`, `importCount.ignored: 1`, and ``E7617 "Organisation unit: `W42FSibOu01` not in hierarchy of current user: `W42FUser001`"`` whose `objects` carries only `organisationUnit` and `user`, naming neither the scope nor an ancestor; `dryRun=true` and a real import answer the same, and the same row at a Bo chiefdom answers `200 SUCCESS`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1. A capture-only user scoped to Bo (`O6uvpzGd5pu`) writing at a sibling-of-scope organisation unit (Kenema `kJq2mPyFEHo`, a child of the root) gets `409`, status `ERROR`, every `importCount` zero, and ``E8011 "Current user cannot enter data for org unit(s): `[kJq2mPyFEHo]`"`` whose `objects` carries only `args`, naming neither the scope nor an ancestor. `dryRun=true` and a real import answer the same way, and the same row at an in-scope Bo chiefdom answers `200 SUCCESS`.

**Repro:**

```bash
# a) a capture-only user scoped to one level-2 subtree (Bo, O6uvpzGd5pu).
curl -s -u admin:district -X POST http://localhost:8080/api/userRoles \
  -H 'Content-Type: application/json' \
  -d '{"name":"Capture Only","authorities":["F_DATAVALUE_ADD","F_EXPORT_DATA","M_dhis-web-dataentry"]}'
# -> a role uid, used below as <ROLE>
curl -s -u admin:district -X POST http://localhost:8080/api/users \
  -H 'Content-Type: application/json' \
  -d '{"username":"capture","firstName":"Cap","surname":"Ture","password":"District#5Capture",
       "userRoles":[{"id":"<ROLE>"}],"organisationUnits":[{"id":"O6uvpzGd5pu"}]}'

# b) an org unit that is a SIBLING of that scope (a child of the root, not of Bo):
curl -s -u admin:district -X POST http://localhost:8080/api/organisationUnits \
  -H 'Content-Type: application/json' \
  -d '{"id":"FzBiZplM2ba","code":"EX_SIB","name":"Sibling of scope","shortName":"Sib",
       "openingDate":"2025-01-01","parent":{"id":"ImspTQPwCqd"}}'
# -> 201 Created — creating it is fine.

# c) a data set assigned to both org units, public data-write, holding one data element,
#    then write a data value at the sibling org unit AS THE CAPTURE USER:
curl -s -u capture:District#5Capture -X POST \
  'http://localhost:8080/api/dataValueSets?dryRun=true' -H 'Content-Type: application/json' \
  -d '{"dataValues":[{"dataElement":"<DE>","period":"202605","orgUnit":"FzBiZplM2ba","value":"43"}]}'
# -> 409
```

**Expected:** the conflict names the ancestor the account would need, so a caller can act on
it. The user IS assigned an org unit — the write is refused because `FzBiZplM2ba` is not a
DESCENDANT of it, and nothing in the response says so.

**Actual:** a `409` whose conflict is:

```json
{"conflicts":[{"objects":{"args":"[FzBiZplM2ba]"},
  "value":"Current user cannot enter data for org unit(s): `[FzBiZplM2ba]`",
  "errorCode":"E8011","indexes":[0]}],"rejectedIndexes":[0]}
```

`E8011` names the rejected org unit and nothing else: not the scope the account holds, not
the ancestor that would satisfy the check. The account has to be granted the org unit (or an
ancestor of it) through `/api/users/<uid>/organisationUnits` before the write is accepted,
and the caller has to know that is what "cannot enter data" means.

**Impact:** any bootstrap or onboarding workflow that provisions a new org unit structure
under a non-superuser hits this. The fix is to PATCH the user's `organisationUnits` to
include the new ancestor — but that requires knowing the semantics. A run driven as a
superuser never sees the refusal at all, so the failure first appears when the same script
is handed to a real capture account.

**Workaround in this repo:** `examples/client/bootstrap_zero_to_data.py` parents new
OUs under `NOROsloProv` (already in admin's scope via the seeded fixture)
so they inherit descendant-of-scope. The "one-liner" PATCH pattern for
when you must create sibling-of-scope OUs is documented inline as a
comment.

**Expected improvement:** `E8011` should distinguish "this account has no capture scope" from
"org unit X is outside this account's capture tree", and the latter should name the ancestor
that would satisfy the check.

**How to know it's fixed:** the failing POST above names the ancestor chain the capture user
would need, or the DESCENDANT-of-scope rule is documented on the `OrganisationUnit` API
reference page.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_5_live_verifier`

---

### 26. Admin OU scope is cached per session — scope changes need a re-login

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status per major (local stacks, 2026-09-07):** FIXED on `2.41.9.1` and `2.43.1.0`: after the admin's `organisationUnits` is widened on another connection, the pre-existing cookie session's next write at the newly reachable unit answers 200 with no re-login. STILL on `2.42.6.0`: the same session keeps answering 409 while a fresh session answers 200, and `GET /api/me` in the stale session already shows the new scope, so a `/api/me` read does not refresh it. The `close()` + `connect()` in `infra/scripts/seed/loader.py::seed_play` stays for v42. The pre-change refusal is `E7617` on v41/v42 and `E8011` on v43 (#5).

**Status (2026-09-11):** FIXED on `2.41.10` and `2.43.1`, STILL on `2.42.6`. The v41 run was the strict form of the test: a session logged in while the scope was narrow, a pre-change write refused `409 E7617`, the scope widened on another connection, and the **next request on that session is the write itself** — `200 imported:1`, same `JSESSIONID`, no `/api/me` in between, so nothing had to refresh a cache because nothing is cached. `2.43.1` behaves the same way. `2.42.6` still answers `409 E7617` twelve seconds after the scope widened. The `close()` + `connect()` in `infra/scripts/seed/loader.py::seed_play` is earning its keep on v42 only.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. A cookie session opened with `POST /api/auth/login` while the user's scope was narrow got `409 E8011` at an out-of-scope organisation unit; after the scope was widened on another connection (`PATCH /api/users/{uid}` json-patch, `200`), the next request on the same `JSESSIONID` (the write itself, no `/api/me` in between) answered `200 SUCCESS` and the value was stored. Narrowing takes effect just as immediately, so 2.44 keeps no session-scoped scope cache in either direction.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`. A cookie session from `POST /api/auth/login` got `409 E8011` at an out-of-scope organisation unit; after the scope was widened on another connection (`PATCH /api/users/{uid}`, `200`), the next request on the same `JSESSIONID` answered `200 SUCCESS`, and narrowing again took effect on the next request (`409 E8011`).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6, and the cache holds in both directions. A cookie session from `POST /api/auth/login` got `409 E7617` at Kenema while the user was scoped to Bo; after the scope was widened on another connection (`PATCH /api/users/{uid}` json-patch, `200`, read back with Kenema), the same `JSESSIONID` still answered `409 E7617` immediately, 15 seconds later, and after a `GET /api/me` in that session that already listed Kenema, while a fresh login and a Basic-auth request answered `200 imported: 1`. Narrowing back to Bo left the widened session writing at Kenema (`200 imported: 1`) while a fresh login was refused, so on 2.42.7 a scope revocation does not reach an open session: the cache is a revocation gap, not only a bootstrap inconvenience. Expected and Actual below now cover the narrowing.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** FIXED, unchanged from 2.43.1. A cookie session from `POST /api/auth/login` got `409 E8011` at an out-of-scope organisation unit. After the user's scope was widened on another connection (`PATCH /api/users/{uid}` json-patch, `200`), the next request on the same `JSESSIONID` was the write itself, with no `/api/me` in between: it answered `200 SUCCESS` and the value read back. Narrowing again took effect on the next request (`409 E8011`), so 2.43.2 keeps no session-scoped scope cache in either direction.

**Repro:**

```bash
# Fresh admin user logs in, admin has empty OU scope (fresh DB state):
JS=$(curl -s -u admin:district -c - http://localhost:8080/api/me | awk '/JSESSIONID/{print $7}')

# Attach admin to the newly-imported country root:
curl -s -u admin:district -H "Content-Type: application/json" \
  "http://localhost:8080/api/users/M5zQapPyTZI" \
  -X PUT \
  -d '{"id":"M5zQapPyTZI","organisationUnits":[{"id":"ImspTQPwCqd"}]}' \
  -o /dev/null -w '%{http_code}\n'
# 200 OK — user PUT succeeded.

# Try writing a data value for an OU under that root WITHIN the same session:
curl -s -u admin:district -X POST -H "Content-Type: application/json" \
  -b "JSESSIONID=$JS" \
  --data '{"dataValues":[{"dataElement":"I78gJm4KBo7","period":"202406","orgUnit":"ABM75Q1UfoP","value":"42"}]}' \
  'http://localhost:8080/api/dataValueSets'
# 409: "Organisation unit: `ABM75Q1UfoP` not in hierarchy of current user: `M5zQapPyTZI`"

# Re-login (new session) — same user, same scope PUT already applied:
curl -s -u admin:district -c /tmp/new-session http://localhost:8080/api/me >/dev/null
curl -s -u admin:district -X POST -H "Content-Type: application/json" \
  -b /tmp/new-session \
  --data '{"dataValues":[{"dataElement":"I78gJm4KBo7","period":"202406","orgUnit":"ABM75Q1UfoP","value":"42"}]}' \
  'http://localhost:8080/api/dataValueSets'
# 200 OK — now the write lands.
```

DHIS2 caches the user's `organisationUnits` + `dataViewOrganisationUnits`
+ `teiSearchOrganisationUnits` scope at session creation time and reuses
it for every subsequent authorization check on that session. Scope
updates via `PUT /api/users/{uid}` (or JSON Patch) are persisted to the
DB but don't invalidate the active session's cached scope.

**Expected:** PUT to `/api/users/{uid}` invalidates the affected
user's cached session scope, or at minimum a follow-up `/api/me`
refreshes it. A narrowing applies on the next request, as it does on
2.43.2.

**Actual:** the scope change is DB-visible but not session-visible.
Any data-value / tracker / metadata write in the same session continues
to use the pre-change scope and fails with
`E7617 Organisation unit not in hierarchy of current user`. On 2.42.7 the
same holds for a narrowing: a session opened while an organisation unit was
in scope keeps writing there after the scope is cut back, while a fresh login
is refused.

**Impact:** automated bootstrap scripts that (a) import org units,
(b) attach admin to the root, (c) write data values have to re-login
between (b) and (c). Stop-the-world if the call chain is long.

**Workaround in this repo:**
`infra/scripts/seed/loader.py::seed_play` calls `client.close()` +
`client.connect()` after `assign_admin_to_sierra_leone` so subsequent
data-value + tracker POSTs go through a fresh session.

**Expected upstream fix:**
- `PUT /api/users/{uid}` invalidates that user's session-scope cache.
- Or `/api/me` refreshes cached scope on read.
- Or the scope check falls back to the DB when the cached value
  would reject an OU that IS in the user's persisted scope.

**How to know it's fixed:**
- The cURL sequence above succeeds on the first write (no re-login)
  when the user's `organisationUnits` field in the DB covers the
  target OU.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_26_live_verifier`

---

### 45. v41: `GET /api/authorities` returns 500

The global authority inventory endpoint works on v42 and v43 (returns
`{"systemAuthorities": [{"id", "name"}, ...]}`, ~250 entries) but 500s on v41.
Anything that wants to validate authority strings against the live inventory
(e.g. a security-audit taxonomy check) cannot do so on v41.

**Observed on:** DHIS2 2.41 (`https://play.im.dhis2.org/dev-2-41`, 2026-06-12). Login as `admin/district`.

**Status on v41 (2026-09-07):** FIXED on the released `2.41.9.1` (`play.im.dhis2.org/stable-2-41-9-1`
and the local stack answer 200 with the `systemAuthorities` envelope); still 500 on the
`2.41.11-SNAPSHOT` nightly (`dev-2-41`, rev `476e0b6`), with `Cannot invoke
"org.apache.struts2.dispatcher.Dispatcher.getConfigurationManager()"` in the body.

**Status (2026-09-11):** the fault is deployment-dependent, not version-dependent, and both halves of the 2026-09-07 status above are false. Local `2.41.10` rev `1a3484f` answers `500 {"message":"Cannot invoke \"org.apache.struts2.dispatcher.Dispatcher.getConfigurationManager()\" because the return value of \"org.apache.struts2.dispatcher.Dispatcher.getInstance()\" is null"}` on three consecutive attempts, while `play.im.dhis2.org/stable-2-41-10` — the same release **and the same revision** — answers 200 with the `systemAuthorities` envelope, and `dev-2-41` (`2.41.11-SNAPSHOT` rev `a7ae83f`) answers 200 too. The difference is what the deployment mounts: the API-only container carries none of the legacy Struts apps the play image serves. Any check that skips on v41 by version is testing the wrong thing — a live taxonomy validation has to probe the instance.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. `GET /api/authorities` answers `200` with the `systemAuthorities` envelope on the API-only local container (the deployment shape that answered 500 on `2.41.10`) and on `play.im.dhis2.org/dev`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE. `GET /api/authorities` answers `200` with the `systemAuthorities` envelope on the API-only local container (220 entries, the deployment shape that answered 500 on `2.41.10`) and on play `stable-2-42-7` (232 entries); the defect is v41-only.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** FIXED. `GET /api/authorities` answers `200` with the `systemAuthorities` envelope on the API-only local container (220 entries), the deployment shape that answered 500 on `2.41.10`, and on `play.dhis2.org/2.43` (234 entries; the play deployment carries more apps).

**Repro:**

```bash
curl -s -o /dev/null -w '%{http_code}' -u admin:district \
  'https://play.im.dhis2.org/dev-2-41/api/authorities'
# 500
curl -s -o /dev/null -w '%{http_code}' -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/authorities'
# 200
```

**Expected:** 200 with the same `systemAuthorities` envelope v42/v43 return.

**Actual:** HTTP 500 with an empty body.

**Workaround:** none in this repo yet — no code reads `/api/authorities` today.
A live taxonomy-validation test probes the instance and treats a 500 here as a
deployment fact, since the same release and revision answers 200 behind the play
deployment and 500 in the API-only container.

---

### 56. v41 serves `passwordLastUpdated` twice — flat and nested under `userCredentials`; v42/v43 serve only the flat field

**Observed on:** released `2.41.9` (`dhis2/core`, `make dhis2-run DHIS2_VERSION=v41`) and play `2.41.10`, against play `2.42.7` / `2.43.2`. The generated client trees carry the v41 `userCredentials: UserCredentialsDto` block; v42/v43 have no `UserCredentials` class and expose only the top-level field. The DHIS2 source at `dhis-2/dhis-api/.../user/User.java` (master, 2.44-SNAPSHOT) annotates `getPasswordLastUpdated()` with `@JsonProperty` directly on `User`, serialising it flat with no `UserCredentials` class present.

**Status (2026-09-07):** STILL on `stable-2-41-9-1` and `dev-2-41`; v42 and v43 channels serve only the flat field.

**Status (2026-09-11):** STILL on all three, and this is the wording the entry needs: the duplicate wrapper is intact on `2.41.10` (the flat field and `userCredentials[passwordLastUpdated]` both answer, with the same value), while `2.42.6` and `2.43.1` serve the flat field only and drop the nested selector with no key and no diagnostic. The split is the entry; neither side is a defect on its own.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. 2.44 follows 2.42/2.43: `fields=passwordLastUpdated,userCredentials[passwordLastUpdated]` returns the flat `passwordLastUpdated` only and drops the nested selector with no key and no diagnostic.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. `fields=username,passwordLastUpdated,userCredentials[passwordLastUpdated]` returns the flat `passwordLastUpdated` only, and `fields=username,userCredentials[passwordLastUpdated]` or `fields=username,userCredentials` returns `{"username":"admin"}` with no key and no diagnostic, locally and on play `stable-2-42-7`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1. `fields=id,username,passwordLastUpdated,userCredentials[passwordLastUpdated]` returns the flat `passwordLastUpdated` only, and the nested-only selector `fields=username,userCredentials[passwordLastUpdated]` returns `{"username":"admin"}` with no key and no diagnostic, on the local stack and on `play.dhis2.org/2.43`.

**Repro:**

```bash
# v41 answers BOTH selectors, with the same value:
curl -sg -u admin:district \
  'http://localhost:8080/api/users?fields=id,username,passwordLastUpdated,userCredentials[passwordLastUpdated]&pageSize=2'
# {"users":[{"username":"admin",
#            "passwordLastUpdated":"2026-05-10T15:00:47.564",
#            "userCredentials":{"passwordLastUpdated":"2026-05-10T15:00:47.564"},
#            "id":"M5zQapPyTZI"}]}

# v42/v43 answer only the flat one; the nested selector comes back empty:
curl -sg -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/users/xE7jOejl9FI.json?fields=username,passwordLastUpdated'
# {"username":"admin","passwordLastUpdated":"2014-12-18T20:56:05.264"}
curl -sg -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/users/xE7jOejl9FI.json?fields=username,userCredentials%5BpasswordLastUpdated%5D'
# {"username":"admin"}
```

**Expected:** one field path per fact. A resource either carries `passwordLastUpdated` or carries a `userCredentials` block holding it, not both.

**Actual:** v41 emits the same timestamp twice, once flat on the `User` and once inside a `userCredentials` wrapper that v42 removed. v42/v43 emit only the flat field. A single version-neutral `fields=passwordLastUpdated` selector therefore works on all three majors — the `userCredentials` wrapper is a v41-only wire artifact that duplicates a field already present beside it, and a caller reading the nested path against v42/v43 gets a silently empty object rather than an error.

**Impact:** the password-age hygiene signal, "active accounts whose password is older than the threshold or never set", can read one selector on every major. A caller that follows the v41 `userCredentials` shape gets nothing on v42/v43 and no diagnostic, which is the direction that fails silently.

**Workaround in this repo:** per-tree `_wire.py` selects the field path: v41 requests `userCredentials[passwordLastUpdated]` and reads the nested value; v42/v43 request the flat `passwordLastUpdated` and read the top-level value. Both feed the version-invariant `password_last_updated` field on `UserHygiene`, so the hygiene reducer stays version-neutral. The v41 branch is belt-and-braces on `2.41.9` / `2.41.10`, where the flat field is populated too, and is what keeps an older 2.41.x patch readable. See `password_last_updated` + `USER_FIELDS` in [`dhis2w_security/v43/_wire.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/_wire.py) and the password-age aggregate in [`dhis2w_security/core/hygiene.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/hygiene.py).

**How to know it's fixed:** v41 drops the duplicate `userCredentials` wrapper, at which point the per-tree `USER_FIELDS` split collapses into one selector. Mirrors the 2FA `_wire` split (DHIS2_ISSUES.md #58).

**Verifier:** none yet.

---

### 58. v42/v43: `/api/users` exposes no 2FA state for other users (admin 2FA audit moved to `/api/users/twoFactor`, master-only)

**Observed on:** DHIS2 `2.42.6-SNAPSHOT` (`play.im.dhis2.org/dev-2-42`) and `2.43.1-SNAPSHOT` (`play.im.dhis2.org/dev-2-43`), 2026-06-18. v41 (`2.41.9-SNAPSHOT`) is unaffected.

**Status on the released 2.42.6 and 2.43.1 (play, 2026-09-07):** `/api/users/twoFactor` and
`/api/users/twoFactor/summary` are routed and answer `403 "Access is denied, requires one Authority
from [ALL]"` to play's `admin` (who lacks `ALL`); v41 still answers 404. The `/api/users` half is
unchanged on every channel.

**Status (2026-09-11):** the entry's own fix criterion is met on both released majors that carry the endpoints. Probed as a holder of `ALL` on the local stacks, `/api/users/twoFactor/summary` and `/api/users/twoFactor` answer `200` with real data on `2.43.1` and `2.42.6`; the `403 "... requires one Authority from [ALL]"` the 2026-09-07 run recorded is play's admin lacking `ALL`, not the release. Not applicable on `2.41.10`, which never mounted them: `/api/users` still carries `twoFactorEnabled` and both replacement routes answer `404 E1005 "User with id twoFactor could not be found."` What is left of the entry is the v41-to-v42 move itself.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED by the entry's own criterion. As a holder of `ALL`, `/api/users/twoFactor/summary` answers 200 (`privileged.withAllAuthorityMissing2FA: 1`) and `/api/users/twoFactor` answers 200 with per-user `twoFactorType`. `/api/users` still drops `twoFactorEnabled` and `twoFactorType` silently, which is the v42+ design the entry describes.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** FIXED by the entry's own criterion, unchanged from 2.42.6. As a holder of `ALL`, `/api/users/twoFactor/summary` answers `200` (`privileged.withAllAuthorityMissing2FA: 1`) and `/api/users/twoFactor` answers `200` with per-user `twoFactorType`; `/api/users` still drops `twoFactorEnabled` and `twoFactorType` silently (also under `fields=*`), `/api/me` serves `twoFactorType`, and play's `admin`, which lacks `ALL`, gets `403 "requires one Authority from [ALL]"`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** FIXED by the entry's own criterion, unchanged from 2.43.1. As a holder of `ALL` on the local stack, `/api/users/twoFactor/summary` answers `200` (`privileged.withAllAuthorityMissing2FA: 1`) and `/api/users/twoFactor` answers `200` with a per-user `twoFactorType`. On `play.dhis2.org/2.43`, whose `admin` lacks `ALL`, both answer `403 "Access is denied, requires one Authority from [ALL]"`. `/api/users` still drops `twoFactorEnabled` and `twoFactorType` silently on both.

**Repro:**

```bash
# v41 exposes per-user 2FA state on the User resource:
curl -s -u admin:district \
  'https://play.im.dhis2.org/dev-2-41/api/users/xE7jOejl9FI.json?fields=username,twoFactorEnabled'
# {"username":"admin","twoFactorEnabled":false}

# v42/v43 silently drop every 2FA field, even fields=* on a single user:
curl -s -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/users/xE7jOejl9FI.json?fields=username,twoFactorEnabled,twoFactorType'
# {"username":"admin","id":"xE7jOejl9FI"}   <- no 2FA field at all
```

**Expected:** an admin-readable per-user 2FA state on `/api/users`, so an operator can audit which privileged accounts lack 2FA.

**Actual:** v42 removed every admin-readable surface for another user's 2FA state (the User resource ACL was too coarse; anyone who could read users would have seen every user's 2FA enrolment). `/api/me.twoFactorType` still works for the calling user only. Replacement superuser-only audit endpoints (`GET /api/users/twoFactor/summary`, `GET /api/users/twoFactor`) were added on master via [dhis2-core#23925](https://github.com/dhis2/dhis2-core/pull/23925) (DHIS2-20097) but are **not backported** to released 2.42 / 2.43 yet.

**Impact:** the security audit's headline hygiene signal, "superuser without 2FA", is computable from `/api/users` only on v41. On v42/v43 it requires the new `/api/users/twoFactor` endpoints, which 404 until the backport lands and 403 unless the auditing account holds ALL.

**Workaround in this repo:** per-tree `_wire.py` selects the 2FA source: v41 reads `twoFactorEnabled` (falling back to `userCredentials.twoFA`) from `/api/users`; v42/v43 read `GET /api/users/twoFactor/summary` (`privileged.withAllAuthorityMissing2FA`). The hygiene check ([`dhis2w_security/core/hygiene.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/hygiene.py)) degrades to a clear note on v42/v43 when the endpoint returns 404 (not backported) or 403 (auditing account is not a superuser), instead of a false all-clear.

**How to know it's fixed:** `GET /api/users/twoFactor/summary` returns 200 for a user holding `ALL` on a released 2.42 / 2.43 patch.

**Verifier:** none yet.

---

### 146. v42: a data value set export outside the account's data scope answers 200 with an empty body

**Observed on:** DHIS2 2.42.7 (`play.im.dhis2.org/stable-2-42-7`), 2026-10-23, as play's `admin`, whose data capture org units there are two districts (`P1HohXRfAkY`, `YuQRtpLP10I`) with no data view or search org units, so the root `ImspTQPwCqd` is outside its scope. Not tried on 2.43.2, where play's `admin` holds the root; not retested on 2.41.10, 2.42.6 or 2.44.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, now reproduced on the local stack. A user whose capture and data view scope is Bo (`O6uvpzGd5pu`) exporting `/api/dataValueSets.json` at the root with `children=true`, or at Kenema (`kJq2mPyFEHo`), gets `200` with a zero-byte body, while an in-scope export with nothing to return answers `200` with a `{"dataSet":...,"dataValues":[]}` document and `/api/tracker/events?orgUnit=ImspTQPwCqd` answers `403 E1006`. The play repro below no longer reproduces: play's `admin` on `stable-2-42-7` now holds the root as a capture organisation unit, and the same request answers `200` with 4822 bytes. The local repro is added below the play one.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE. 2.43.2 already answers the way the fix criterion asks. A user whose capture scope is Bo (with no data view organisation units, and with Bo as data view) exporting `dataValueSets.json?...&orgUnit=ImspTQPwCqd&children=true` gets ``409 {"errorCode":"E2012","message":"User is not allowed to view org unit(s): `[ImspTQPwCqd]`"}``, which names the organisation unit; the same refusal comes back for a sibling district without `children`. An in-scope export answers `200` with a document, also when there is nothing to return. The 200-with-empty-body behaviour is v42-specific.

**Repro:**

```bash
# Local stack, a user scoped to Bo (O6uvpzGd5pu) for capture and data view, with a data set
# assigned at Kenema and the root's descendants:
U="-s -u <scoped-user>:<password>"; B=http://localhost:8080/api
curl $U "$B/dataValueSets.json?dataSet=<ds>&orgUnit=ImspTQPwCqd&children=true&period=202604" -w '%{http_code} %{size_download}\n'
# 2.42.7 -> 200 0      2.43.2 -> 409 E2012 "User is not allowed to view org unit(s): `[ImspTQPwCqd]`"
curl $U "$B/dataValueSets.json?dataSet=<ds>&orgUnit=kJq2mPyFEHo&period=202604" -w '%{http_code} %{size_download}\n'
# 2.42.7 -> 200 0
curl $U "$B/tracker/events?orgUnit=ImspTQPwCqd"
# 403 E1006 "Organisation unit is not part of your search scope: ImspTQPwCqd"

# Play, as the entry was first observed (play's admin held two districts then; it holds the root now):
# Outside admin's scope: 200, zero bytes.
curl -s -u admin:district -o /dev/null -w '%{http_code} %{size_download}\n' \
  'https://play.im.dhis2.org/stable-2-42-7/api/dataValueSets.json?dataSet=pBOMPrpg1QX&period=202507&orgUnit=ImspTQPwCqd&children=true'
# 200 0

# The same request as system: the 16 values.
curl -s -u system:System123 \
  'https://play.im.dhis2.org/stable-2-42-7/api/dataValueSets.json?dataSet=pBOMPrpg1QX&period=202507&orgUnit=ImspTQPwCqd&children=true' | jq '.dataValues | length'
# 16

# In scope with nothing to export answers a document, not nothing:
curl -s -u system:System123 \
  'https://play.im.dhis2.org/stable-2-42-7/api/dataValueSets.json?dataSet=pBOMPrpg1QX&period=190001&orgUnit=DiszpKrYNg8'
# {"dataSet":"pBOMPrpg1QX","completeDate":null,"period":"190001","orgUnit":"DiszpKrYNg8","dataValues":[]}

# Tracker refuses the same situation out loud:
curl -s -u admin:district -o /dev/null -w '%{http_code}\n' \
  'https://play.im.dhis2.org/stable-2-42-7/api/tracker/events?orgUnit=ImspTQPwCqd'
# 403  "Organisation unit is not part of your search scope: ImspTQPwCqd"
```

**Expected:** a 409 or 403 naming the org unit outside the account's data scope, as the tracker endpoints answer.

**Actual:** 200 with an empty body. A client cannot tell the refusal from an export that found nothing unless it notices the body is missing the data set every data value set names.

**Impact:** a client that reads an empty successful body as an empty document turns the refusal into an empty data value set, and a pipeline exporting and importing it reports success having moved nothing.

**Workaround in this repo:** every tree's `Dhis2Client._parse_json` (`packages/dhis2w-client/src/dhis2w_client/v{41,42,43,44}/client.py`) raises `Dhis2ApiError` for a GET answered 200 with an empty body, so `data_values.export()` raises instead of returning an empty `DataValueSet`.

**How to know it's fixed:** the first request above answers 409 or 403 with a message naming `ImspTQPwCqd`.

**Verifier:** none yet.

---

## Metadata API and import

**Summary.** `POST /api/metadata` does not import a self-consistent bundle the way a single transaction should. It drops a back-reference (`ProgramRuleAction.programRule`), trips Hibernate flush errors on data sets with dependencies, rewrites `Option.sortOrder`, sorts a `DELETE` bundle in creation order so a type and its attribute cannot be removed together, answers a multi-type `DELETE` with a 500 that names no object, fails to resolve code-keyed references under `preheatIdentifier=CODE`, and is flaky right after a fresh install, where the built-in tracked entity type collides with imported names. A metadata package that imports cleanly in one pass on paper needs splitting, retries and post-import repair in practice.

**Versions affected:** 2.41.10 (5 of 10), 2.42.7 (9 of 10), 2.43.2 (6 of 10), 2.44-SNAPSHOT `c48aedc` (6 of 10). Not retested or inconclusive: 5 on 2.41.10, 1 on 2.42.7, 3 on 2.43.2, 4 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#22c](#22c-apimetadata-bundle-import-drops-programruleactionprogramrule-link), [#23](#23-single-pass-apimetadata-with-datasets--dependencies-trips-a-hibernate-flush-error), [#24](#24-fresh-installs-built-in-tet-person--teas-first-namelast-name-collide-with-imports-sharing-those-names), [#27](#27-fresh-dhis2-installs-are-flaky-during-first-metadata-import), [#92](#92-apimetadata-import-rewrites-optionsortorder-to-a-0-based-sequence), [#104](#104-post-apimetadataimportstrategydelete-sorts-a-bundle-in-creation-order-so-a-type-and-the-attribute-it-collects-cannot-be-removed-in-one-post), [#119](#119-a-multi-type-post-apimetadataimportstrategydelete-answers-500-transaction-silently-rolled-back-naming-no-object), [#124](#124-preheatidentifiercode-does-not-resolve-code-keyed-references-and-names-a-uid-that-appears-nowhere-in-the-payload), [#149](#149-post-apimetadatadryruntrue-commits-the-bundle-dryrun-is-not-a-metadata-import-parameter-and-the-importer-accepts-it-without-a-word), [#150](#150-atomicmode-on-apimetadata-takes-only-all-and-none-and-silently-treats-object-or-any-unknown-value-as-all).

### 22c. `/api/metadata` bundle import drops `ProgramRuleAction.programRule` link

**Sibling quirk on the same resource family:**
`/api/schemas/programRuleVariable` reports the source-type property as
`{name: programRuleVariableSourceType, fieldName: sourceType}`, but the wire
only accepts the long `programRuleVariableSourceType` form. Any client that
derives wire keys from `fieldName` (as a `/api/schemas`-driven generator does)
emits `sourceType`, which DHIS2 accepts with 201 and then silently stores as
null. The program-rule accessors in `dhis2w-client` name the long form
explicitly in their fields selectors and payloads for that reason.

**Status per major (local stacks, 2026-09-07):** STILL on all three: one `/api/metadata` bundle carrying `programRules` and `programRuleActions` that name them answers 200 and the action reads back without its `programRule`; a second post of the actions alone restores the link.

**Status (2026-09-11):** STILL on all three: one bundle carrying `programRules` and `programRuleActions` answers `created: 2` (`status: OK` on v41) and the action reads back with `programRule` absent.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. One `/api/metadata` bundle answers `status: OK, created: 2`, the action reads back without `programRule` and the rule's `programRuleActions` is `[]`; a single `POST /api/programRuleActions` links both sides. The `programRuleVariableSourceType` / `fieldName: sourceType` sibling is unchanged.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. One `/api/metadata` bundle with a rule and an action naming it answers `status: OK, created: 2`; the action reads back without `programRule` and the rule's `programRuleActions` is `[]`, while a single `POST /api/programRuleActions` links both sides. The `fieldName: sourceType` sibling has moved: a `POST /api/programRuleVariables` using `sourceType` is now refused `409 E4000 "Missing required property programRuleVariableSourceType"` (plus `E4090`) instead of answering 201 and storing null, while the schema still reports `fieldName: sourceType`, the key the wire refuses.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. One `/api/metadata` bundle carrying a rule on `IpHINAT79UW` and a `SHOWWARNING` action that names it answers `200 status: OK, created: 2`, the action reads back with no `programRule` key and the rule's `programRuleActions` is `[]`; a single `POST /api/programRuleActions` answers 201 and links both sides. `/api/schemas/programRuleVariable` still reports `{name: programRuleVariableSourceType, fieldName: sourceType}`.

**Repro:**

```bash
# Bundle both rule and action with the back-reference on the action:
cat >/tmp/bundle.json <<'JSON'
{
  "programRules": [
    {"id": "PrTst001abc", "name": "probe",
     "program": {"id": "eke95YJi9VS"}, "condition": "true", "priority": 1}
  ],
  "programRuleActions": [
    {"id": "PraTst001ab", "programRule": {"id": "PrTst001abc"},
     "programRuleActionType": "SHOWWARNING",
     "dataElement": {"id": "DEancVisit1"},
     "content": "probe warning"}
  ]
}
JSON
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  --data @/tmp/bundle.json \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE'
# Both objects created (status=OK, typeReports show created=1 each).

# But the rule ↔ action link is one-way-missing:
curl -s -u admin:district \
  'http://localhost:8080/api/programRuleActions/PraTst001ab?fields=id,programRule[id]'
# {"programRule":null,"id":"PraTst001ab"}
#                 ^^^^ back-reference dropped.

curl -s -u admin:district \
  'http://localhost:8080/api/programRules/PrTst001abc?fields=programRuleActions[id]'
# {"programRuleActions":[]}  ← forward collection empty too.

# Direct POST to the single-resource endpoint DOES establish both sides:
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  -d '{"id":"PraTst002cd","programRule":{"id":"PrTst001abc"},
       "programRuleActionType":"SHOWWARNING",
       "dataElement":{"id":"DEancVisit1"},
       "content":"probe 2"}' \
  'http://localhost:8080/api/programRuleActions'
curl -s -u admin:district \
  'http://localhost:8080/api/programRuleActions/PraTst002cd?fields=programRule[id]'
# {"programRule":{"id":"PrTst001abc"},"id":"PraTst002cd"}  ← link established.
```

**Expected:** bundle import respects the same reference fields the
single-resource POST respects. Declaring `programRule: {id: X}` on
each action in a bundle should wire both directions the same way an
individual POST does.

**Actual:** the bundle importer's resolution order ignores the
action → rule back-reference. The only way to make the link stick
inside a bundle is to declare the owning rule's
`programRuleActions: [{id: ...}]` collection explicitly (the
forward side). Single-resource POSTs don't need this workaround.

**Impact:** seed scripts + metadata exports that ship rules + actions
together produce orphan actions. Bulk-import tooling that doesn't
know about this quirk fails silently — DHIS2 returns OK, both objects
land, but the rules don't fire at runtime because their action
collection is empty.

**Workaround in this repo:**
`infra/scripts/build_e2e_dump.py::create_program_rules` declares
`programRuleActions: [{id: PRA_*_UID}]` on every ProgramRule in the
seeded bundle (not just the action → rule back-reference on each
action). Both directions of the link verify post-import.

**Expected upstream fix:**
- Bundle importer resolves `ProgramRuleAction.programRule` references
  the same way single-resource POSTs do, establishing both directions
  of the link.
- Alternatively, warn when an action's declared `programRule` can't
  be linked so callers don't ship orphans thinking the seed succeeded.

**How to know it's fixed:**
- `POST /api/metadata` with a bundle containing `{programRules: [...], programRuleActions: [{programRule: {id: X}, ...}]}`
  produces rules whose `programRuleActions` collection is non-empty on
  follow-up GET.

**Verifier:** none yet.

---

### 23. Single-pass `/api/metadata` with DataSets + dependencies trips a Hibernate flush error

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`) against a fresh, empty install.

**Status per major (local stacks, 2026-09-07):** a small single-pass bundle (category options, categories, a category combo, data elements, an organisation unit, a data set with a section; `atomicMode=OBJECT`, `preheatIdentifier=CODE`) imports with 200 and `DataSet.stats.created: 1` on `2.41.9.1`, `2.42.6.0` and `2.43.1.0` alike, with no `DataSet.periodType` flush error. The entry's own repro (about 1300 organisation units on a fresh install) was not run; the seed's three-pass import stays until it is.

**Status (2026-09-11):** INCONCLUSIVE on all three: the entry's ~1300-organisation-unit fresh-install repro cannot be staged on a seeded stack, and no worker may bring a stack up from an empty database. A small single-pass bundle imports `200` on every major (`created: 9` on `2.41.10`) with no `DataSet.periodType` flush error, as in the 2026-09-07 run. The seed's three-pass import stays.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** INCONCLUSIVE. The fresh-install repro cannot be staged on a seeded stack; a small single-pass bundle with a data set and a section imports `200, created: 9` with no `DataSet.periodType` flush error.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** INCONCLUSIVE, unchanged from rev `b732899`. A small single-pass bundle with a data set and a section imports with `200 created: 9`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. This is the first full reproduction since the entry was filed: a fresh, empty database (Flyway bootstrap) and one `/api/metadata` POST of the play bundle (1332 organisation units, 67 data elements, 2 data sets, sections, a data entry form, programs, visualizations, 1607 objects; `atomicMode=OBJECT&preheatIdentifier=CODE&skipSharing=true`). It answers `409 "org.hibernate.PropertyValueException: not-null property references a null or transient value : org.hisp.dhis.dataset.DataSet.periodType"` and nothing is committed. The same happens on a second fresh boot with `atomicMode=NONE`. The two-pass split imports `200` on the same database (created 1600, then 5 with 2 data sets). Two references to user groups absent on a fresh DB had to be removed first, or validation rejects everything before the flush. `atomicMode=OBJECT` in this repro is not a metadata mode and behaves like `ALL` (#150).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** FIXED (the first fresh-install run on v43; 2.42.7 reproduces it with the same bundle). On a fresh empty database, one `/api/metadata` POST of the v43 play bundle (1332 organisation units, 67 data elements, 2 data sets, sections, a data entry form, programs, visualizations, maps, dashboards; 1605 objects; `atomicMode=OBJECT&preheatIdentifier=CODE&skipSharing=true`) answers `200 created 1605`, DataSet `created 2`, with no `DataSet.periodType` flush error. The only remaining failure on that path is the map-layer period one (#138): two edits were needed first, the user group references absent on a fresh DB (as on v42) and the two map views carrying fixed `periods` (`2024`, `2025`). Without the second edit the single pass answers `409 TransientObjectException ... org.hisp.dhis.period.Period` (#138), under `OBJECT` and `NONE` alike, and so does pass 1 of the two-pass split, so the split no longer helps there.

**Repro:**

```bash
# Bundle pulled by `infra/scripts/pull_play_fixtures.py` from play.dhis2.org
# (Sierra Leone). Contents: ~1300 OUs, 67 DataElements, 2 DataSets, 23 LegendSets,
# 5 Categories, 4 CategoryCombos, 2 Programs, 3 Dashboards, 23 Visualizations,
# everything else transitively required.
curl -s -u admin:district -X POST \
  -H 'Content-Type: application/json' \
  --data @infra/fixtures/play/full_bundle.json \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT&preheatIdentifier=CODE'
# 409 Conflict
# {
#   "httpStatus": "Conflict",
#   "status": "ERROR",
#   "message": "org.hibernate.PropertyValueException: not-null property references a null or transient value : org.hisp.dhis.dataset.DataSet.periodType"
# }
```

The bundle's DataSets have `periodType: "Monthly"` at the top level — it's
present in the payload, not null. The Hibernate exception surfaces during a
partial flush somewhere inside the importer's dependency-resolution phase
and rolls back the entire transaction. `atomicMode=OBJECT` doesn't help —
the exception happens before per-object error reports can be assembled.

**Expected:** a single `/api/metadata` POST resolves the full dependency
graph. The importer's preheat should settle DataElement / Category
references before DataSet flushes so Hibernate doesn't see a transient
DataSet during mid-transaction validation.

**Actual:** Hibernate's flush order inside a single transaction trips
a null-check on `DataSet.periodType` even though the property is set
on the object. Splitting DataSets + sections + dataEntryForms into a
second request avoids the flush collision.

**Impact:** bulk metadata imports derived from play.dhis2.org (or any
instance where the dataset is entangled with categories / category
combos / data entry forms) need custom two-pass orchestration.
Client libraries doing "dump one bundle" seeds see a cryptic 409 on
fresh DHIS2 installs.

**Workaround (splitting the import into two passes):**

```bash
# Pass 1 — everything except dataSets / sections / dataEntryForms:
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  --data @infra/fixtures/play/first_pass.json \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT&preheatIdentifier=CODE'
# 200 OK — every object except the deferred trio imports.

# Pass 2 — dataSets + sections + dataEntryForms ONLY:
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  --data @infra/fixtures/play/second_pass.json \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT&preheatIdentifier=CODE'
# 200 OK — both dataSets import cleanly now that deps are settled.
```

Note: the `infra/fixtures/play/*.json` files in the repro no longer exist as
checked-in fixtures — the play fixtures are split per major under
`infra/fixtures/v{41,42,43}/play/` (pulled by `infra/scripts/pull_play_fixtures.py`),
and the two-pass split is implemented in `infra/scripts/seed/loader.py` rather
than as pre-split JSON files.

**Workaround in this repo:**
`infra/scripts/seed/loader.py::import_metadata_bundle` splits the
bundle into two `/api/metadata` POSTs: pass 1 excludes
`dataSets / sections / dataEntryForms`, pass 2 covers exactly those
three. Each pass uses `atomicMode=OBJECT` + `preheatIdentifier=CODE`.

**Expected upstream fix:**
- Importer's preheat includes DataSets before flush-phase validation
  kicks in, or defers DataSet flush until after its DE / CC refs are
  fully persisted.
- Alternatively, the error report surfaces at object level rather
  than as a bare Hibernate trace, so callers can see which DS is
  affected.

**How to know it's fixed:**
- The single-POST path above returns 200 OK with `status=OK` and
  non-zero `typeReports[DataSet].stats.created` against a fresh
  DHIS2 install.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_23_live_verifier`

---

### 24. Fresh install's built-in TET "Person" + TEAs "First name"/"Last name" collide with imports sharing those names

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status (2026-09-07):** the name ladder in `infra/scripts/seed/loader.py` ran on three fresh installs today (`2.41.9.1`, `2.42.6.0`, `2.43.1.0`, each Flyway-bootstrapped from an empty database) and needed no suffixed fallback on any of them; the log does not record whether an `E5003` fired and was cleared, so the collision itself was not observed directly. The workaround stays.

**Status (2026-09-11):** PARTIAL on all three, unchanged in shape: the name-collision half holds (`409 E5003 "Property `name` with value `Person` ... already exists on object nEenWmSyUEp"`, and the same on `shortName`), while the fresh-install half is unobservable because every seed's `Person` is the demo `nEenWmSyUEp`, not the fresh-install built-in `FsgEX4d3Fc5`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** PARTIAL. The name collision holds (`409 E5003 "Property shortName with value Person ... already exists on object nEenWmSyUEp"`); the fresh-install built-in `FsgEX4d3Fc5` is not observable on the seeded stack.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, unchanged from 2.42.6. A different-UID `Person` TET answers `409 E5003` on both `name` and `shortName` against `nEenWmSyUEp`, and a `First name` TEA answers `E5003` against `w75KJ2mc4zz`; the fresh-install built-in `FsgEX4d3Fc5` answers 404 on the seeded stack. A fresh 2.42.7 install has no built-in tracked entity type at all (`trackedentitytype` held 0 rows after the Flyway bootstrap), so the fresh-install premise does not apply to this release.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, unchanged in shape. `POST /api/trackedEntityTypes` with a new UID and `name`/`shortName` `Person` answers `409` with `E5003` on both `name` and `shortName` ("already exists on object nEenWmSyUEp"); the fresh-install built-in `FsgEX4d3Fc5` answers 404 on the seed (the TEAs are `w75KJ2mc4zz` / `zDhUuAYrxNC`). As on 2.42.7, a fresh 2.43.2 install has no built-in tracked entity type (count 0 after the Flyway bootstrap), so the fresh-install premise does not apply. Play 2.43.2 also holds `Person` as `nEenWmSyUEp`.

**Repro:**

```bash
# Fresh DHIS2 install — what's already in there:
curl -s -u admin:district 'http://localhost:8080/api/trackedEntityTypes?fields=id,name&paging=false' | jq
# {"trackedEntityTypes":[{"id":"FsgEX4d3Fc5","name":"Person"}]}
curl -s -u admin:district 'http://localhost:8080/api/trackedEntityAttributes?fields=id,name&paging=false' | jq
# {"trackedEntityAttributes":[{"id":"gskc6FLk1pQ","name":"First name"},{"id":"aIeQSP9rwIu","name":"Last name"}]}

# Import a TET with a different UID but the same name:
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  -d '{"id":"nEenWmSyUEp","name":"Person","shortName":"Person"}' \
  'http://localhost:8080/api/trackedEntityTypes'
# 409 Conflict — E5003
# "Property `name` with value `Person` on object Person [nEenWmSyUEp] (TrackedEntityType) already exists on object FsgEX4d3Fc5"
```

TET.name, TET.shortName, TEA.name, and TEA.shortName are all UNIQUE at the
database level. Any bulk import that ships a different-UID "Person" TET
(or "First name" / "Last name" TEAs) with the intent of augmenting DHIS2's
defaults fails the unique constraint.

**Expected:** either (a) DHIS2 updates the existing object by UID (fails
cleanly with something like E5002 referencing the actual collision), or
(b) the built-in "Person" / "First name" / "Last name" don't ship with
unique constraints so sample-data bundles can bring their own.

**Actual:** imports must either rename their objects, delete the built-in,
or skip them entirely. A rename with a suffix like "Person (Play)" imports,
but it leaves a second TET in the instance that downstream consumers do not
expect and puts a word nobody can explain in front of every reader.

**Impact:** any production DHIS2 instance restoring a Sierra-Leone-derived
metadata bundle (play.dhis2.org is the reference tracker demo) hits this
on bootstrap. Bundle tooling can't "just import" — it needs renaming or
UID-remapping logic.

**Workaround in this repo:**
`infra/scripts/seed/loader.py::resolve_tracked_entity_names` posts the
TrackedEntityType + TrackedEntityAttribute sections under the names the
fixture carries, reads the E5003 rows off the import report, looks up the
object already holding each name, asks `/api/tracker/trackedEntities`,
`/api/programs`, and `/api/trackedEntityTypes` what references it, and
deletes it when nothing does — then posts the clean name again. Only a
name whose blocker survives takes the ` (Play)` suffix, and the seed logs
which name kept it and why. Against `dhis2/core:2.43.1.0` no built-in
stands in the way and every name imports clean.

**Expected upstream fix:**
- Loosen the UNIQUE constraint on `trackedEntityType.name` /
  `trackedEntityAttribute.name` (keep it per-namespace or drop it).
- Or export/publish the "default" built-in UIDs (`FsgEX4d3Fc5`,
  `gskc6FLk1pQ`, `aIeQSP9rwIu`) so sample-data maintainers can remap
  their bundles to match on bootstrap.

**How to know it's fixed:**
- Importing a TET with `name="Person"` + any novel UID succeeds
  alongside the fresh-install built-in, OR the built-in matches a
  standard UID that every community maintainer targets.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_24_live_verifier`

---

### 27. Fresh DHIS2 installs are flaky during first metadata import

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status (2026-09-07):** did not reproduce on the three fresh installs built today (one boot each of `2.41.9.1`, `2.42.6.0`, `2.43.1.0`): no metadata post needed a retry. The retry stays, since the entry describes intermittent behaviour and one boot per major is not a sample.

**Status (2026-09-11):** INCONCLUSIVE on all three: the entry needs a fresh empty-database bring-up plus a large import inside the first minute, and no worker in this sweep may restart a stack. The retry stays.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** NOT RETESTED. It needs a fresh empty-database bring-up and an immediate large import, which this sweep does not perform.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** NOT RETESTED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** INCONCLUSIVE, not reproduced. Two fresh empty-database boots each took a large `/api/metadata` POST the moment `make wait` returned. The 1600-object first pass imported `200` on its first attempt at ready+3 s, and each request that failed did so identically on its retry, so no timing failure appeared. The entry's "partial stats (created=0, ignored=N)" symptom repeats every time from another cause: `atomicMode=OBJECT` is not a metadata atomic mode and behaves like `ALL` (#150). One invalid reference turns the whole 1611-object bundle into `created 0, ignored 1611` (with error reports), on the first attempt and on a retry 11 s later alike.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** INCONCLUSIVE, not reproduced. Five fresh empty-database boots each took a large `/api/metadata` POST the moment `/api/me` answered 200. The four imports that could succeed did so on their first attempt at ready+0 (1571 objects three times, 1605 once, 3 to 4 s each). Every failure was deterministic and repeated identically on a retry: the raw bundle's 60 `E5002` user group references (`created 0, ignored 1611`, ready+0 and ready+10 s alike) and the #138 map period flush error.

**Repro:**

```bash
# Bring up a completely fresh stack from a compose file that starts
# DHIS2 against an empty postgres volume:
docker compose up -d
# Wait for the health check:
until curl -sf -u admin:district http://localhost:8080/api/me >/dev/null; do sleep 5; done

# Immediately try a large /api/metadata POST (1300 OUs, 60+ DEs, viz, dashboards, etc.):
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  --data @big-bundle.json \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE'
# Sometimes 200. Sometimes 409 / 500 with obscure errors:
# - "org.hibernate.PropertyValueException"
# - "org.hibernate.LazyInitializationException"
# - "A end date was not specified in periods, dimensions, filters"
# - partial stats (created=0, ignored=N) with no error reports.

# Same bundle a few seconds later: 200 OK.
```

DHIS2 returns healthy via `/api/me` before its internal
state-machines (Spring bean initialisation, Hibernate SessionFactory
warm-up, periodType / default-category bootstrap, scheduler startup)
finish. Heavy imports run into half-initialised caches and fail with
errors that have nothing to do with the bundle's contents.

**Expected:** `/api/me` returning 200 means DHIS2 is ready to serve
full requests, including large metadata imports.

**Actual:** there's a ~30-60s window after `/api/me` reports healthy
where imports can intermittently fail. Subsequent attempts succeed
because the background init has finished.

**Impact:** any automation that provisions a fresh DHIS2 + immediately
seeds metadata (CI, dev-machine spin-up, integration test bootstrap)
needs retry logic. Error messages are misleading — they look like
bundle bugs but are actually timing bugs.

**Workaround in this repo:**
`infra/scripts/seed/loader.py::seed_play` retries the metadata
bundle POST up to 3 times with a short delay between attempts. If
the first attempt fails, the second or third almost always succeeds
against the same bundle.

**Expected upstream fix:**
- `/api/me` (or a dedicated `/api/health` endpoint) reflects the
  ACTUAL ready state — returns 503 until every bootstrap phase has
  completed.
- Or the public readiness signal is gated behind a deterministic
  post-bootstrap probe.

**How to know it's fixed:**
- Large `/api/metadata` imports succeed on the first attempt
  immediately after `/api/me` returns 200, with no flakiness over
  a series of fresh stack bring-ups.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_27_live_verifier`

---

### 92. `/api/metadata` import rewrites `Option.sortOrder` to a 0-based sequence

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`), while
reseeding this repository's local stack.

The trigger is the option set being a member of the SAME bundle as its options. Importing
options into an option set that already exists leaves `sortOrder` untouched, so a re-tester
who splits the payload sees the values they wrote and reads it as a fix.

**Status per major (local stacks, 2026-09-07):** STILL on all three: an option set imported with its options in one bundle reads back `sortOrder` 0, 1, 2 for input 1, 2, 3; options imported in a later bundle keep their `sortOrder`.

**Status (2026-09-11):** STILL on all three: `1,2,3` in a bundle reads back `0,1,2` with no warning, and options posted into an existing set keep their input order.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An option set imported with its options in one bundle reads back `sortOrder` `0,1,2` for input `1,2,3`, with `status OK` and no warning. Options posted into an existing set keep `1,2,3`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An option set imported with its options in one bundle reads back `sortOrder` `0,1,2` for input `1,2,3` with `status OK` and no warning; options posted into an existing set keep `1,2,3`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An option set imported with its options in one bundle answers `200 status: OK, created: 4` with no warning and reads back `sortOrder` `0,1,2` for input `1,2,3`; options posted into an existing set keep `1,2,3`, and a JSON-patch `replace /sortOrder 1` reads back `1`.

**Repro:**

```bash
# TRIGGER: the option set and its options in ONE bundle.
curl -s -u admin:district -X POST http://localhost:8080/api/metadata \
  -H 'Content-Type: application/json' -d '{
  "optionSets":[{"id":"OptSetSort1","name":"Sort Bundle Set","valueType":"TEXT"}],
  "options":[
    {"id":"OptSortOne1","name":"<5","code":"SORT_LT5","sortOrder":1,"optionSet":{"id":"OptSetSort1"}},
    {"id":"OptSortTwo1","name":">5","code":"SORT_GT5","sortOrder":2,"optionSet":{"id":"OptSetSort1"}},
    {"id":"OptSortThr1","name":"Not stated","code":"SORT_NS","sortOrder":3,"optionSet":{"id":"OptSetSort1"}}]}'
# -> status OK, no warning

curl -s -u admin:district -g \
  "http://localhost:8080/api/optionSets/OptSetSort1?fields=options[id,name,sortOrder]"
# -> sortOrder comes back 0, 1, 2 in payload order: every option shifted down by one

# NON-TRIGGER: create the option set first, import the options into it afterwards.
curl -s -u admin:district -X POST http://localhost:8080/api/metadata \
  -H 'Content-Type: application/json' \
  -d '{"optionSets":[{"id":"OptSetSort2","name":"Sort Option Set","valueType":"TEXT"}]}'
curl -s -u admin:district -X POST http://localhost:8080/api/metadata \
  -H 'Content-Type: application/json' -d '{"options":[
    {"id":"OptSortFou1","name":"<5","code":"SORT2_LT5","sortOrder":1,"optionSet":{"id":"OptSetSort2"}},
    {"id":"OptSortFiv1","name":">5","code":"SORT2_GT5","sortOrder":2,"optionSet":{"id":"OptSetSort2"}},
    {"id":"OptSortSix1","name":"Not stated","code":"SORT2_NS","sortOrder":3,"optionSet":{"id":"OptSetSort2"}}]}'
curl -s -u admin:district -g \
  "http://localhost:8080/api/optionSets/OptSetSort2?fields=options[id,name,sortOrder]"
# -> sortOrder 1, 2, 3, unchanged. Re-importing the identical options leaves them at 1, 2, 3.

# A PATCH of the same field sticks, in either shape.
curl -s -u admin:district -X PATCH http://localhost:8080/api/options/OptSortOne1 \
  -H 'Content-Type: application/json-patch+json' \
  -d '[{"op":"replace","path":"/sortOrder","value":1}]'
curl -s -u admin:district "http://localhost:8080/api/options/OptSortOne1?fields=sortOrder"
# -> {"sortOrder":1}   the value written through PATCH is kept
```

**Expected:** `sortOrder` is stored as sent, or the normalisation is documented and applied
consistently across every write path.

**Actual:** when the option set is a member of the bundle, the importer renumbers its options
into a contiguous 0-based sequence in payload order, silently and with `status: OK`. When the
options arrive alone and attach to an existing set, the sent values survive. `PATCH
/api/options/{uid}` never normalises. The same field therefore has three behaviours across
three write paths, and the one that renumbers is selected by the presence of an unrelated
object in the same payload.

**Impact:** a seed or a generator that states `sortOrder` and then asserts what it wrote
fails on the read-back, for a difference the importer introduced — and only when the payload
happens to carry the option set too, which makes it look intermittent. Round-tripping an
option set through `/api/metadata` is not idempotent against a source of truth that counts
from one, and mixing the write paths leaves an option set whose ordering values came from two
different conventions.

**Workaround in this repo:** the seed scripts state `sortOrder` for readability and do not
assert it on read-back; see the option definitions in
`infra/scripts/seed/fhir_variations.py`. Nothing downstream depends on the absolute values,
only on the relative order, which the rewrite preserves.

**How to know it's fixed:** the read-back above returns `1, 2, 3`.

**Verifier:** none yet.

---

### 104. `POST /api/metadata?importStrategy=DELETE` sorts a bundle in creation order, so a type and the attribute it collects cannot be removed in one post

**What a caller is trying to do.** Undo a metadata bundle with the bundle that created it. A
`trackedEntityAttribute` plus a `trackedEntityType` that collects it is one post to create, and the
obvious removal is the same document with `importStrategy=DELETE`.

**Version observed:** DHIS2 2.43.1 (`dhis2/core:2.43.1`, seeded Sierra Leone demo database).

**Status per major (local stacks, 2026-09-07):** STILL on all three: the single DELETE bundle answers 409 with the foreign-key violation on `trackedentityattributeid` (the integer differs per run; the constraint and table names do not), two posts in the right order succeed. See also #119 for the multi-type bundle that answers 500 instead.

**Status (2026-09-11):** STILL on all three: a raw PostgreSQL foreign-key message (`violates foreign key constraint "fk_trackedentitytypeattribute_trackedentityattributeid"`), no import report, nothing removed.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The single `importStrategy=DELETE` bundle answers `409` with the raw PostgreSQL message `violates foreign key constraint "fk_trackedentitytypeattribute_trackedentityattributeid"` and removes nothing. Two posts (type first, then attribute) both answer `OK`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The single `importStrategy=DELETE` bundle answers `409` with the raw PostgreSQL message `violates foreign key constraint "fk_trackedentitytypeattribute_trackedentityattributeid"` and removes nothing; two posts (type first, then attribute) both answer `200 OK`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The single `importStrategy=DELETE` bundle (attribute plus the type collecting it) answers `409` with the raw PostgreSQL message `violates foreign key constraint "fk_trackedentitytypeattribute_trackedentityattributeid"` (`Key (trackedentityattributeid)=(3646)`) and removes nothing; two posts, type first then attribute, both answer `200 OK` and remove both.

**Repro.**

```bash
cat > bundle.json <<'JSON'
{"trackedEntityAttributes":[{"id":"aBUGrepro01","name":"Bug repro attr","shortName":"Bug repro attr",
  "valueType":"TEXT","aggregationType":"NONE"}],
 "trackedEntityTypes":[{"id":"tBUGrepro01","name":"Bug repro type","shortName":"Bug repro type",
  "trackedEntityTypeAttributes":[{"trackedEntityAttribute":{"id":"aBUGrepro01"}}]}]}
JSON

curl -sf -u admin:district -X POST 'http://localhost:8080/api/metadata?importStrategy=CREATE' \
  -H 'Content-Type: application/json' -d @bundle.json
# {"status":"OK", ...}

curl -s -u admin:district -X POST 'http://localhost:8080/api/metadata?importStrategy=DELETE' \
  -H 'Content-Type: application/json' -d @bundle.json
# HTTP 409
# ERROR: update or delete on table "trackedentityattribute" violates foreign key constraint
# "fk_trackedentitytypeattribute_trackedentityattributeid" on table "trackedentitytypeattribute"
#   Detail: Key (trackedentityattributeid)=(5762) is still referenced from table
#   "trackedentitytypeattribute".
```

Nothing is removed: with the default `atomicMode=ALL` the whole bundle rolls back, so the type
survives too. Posting the same two objects as two bundles - the type first, the attribute second -
removes both.

**Expected.** A `DELETE` import sorts the bundle in reverse dependency order, so the referencing
object goes before the referenced one; or it refuses with an import report naming the object and the
reference that blocks it.

**Actual.** The bundle is sorted the way a create is sorted, the referenced object is deleted first,
and the failure surfaces as a raw PostgreSQL foreign-key message - constraint name, table name, and
an internal integer primary key - rather than as an import conflict a caller can act on.

**Workaround applied in the dhis2w-fhir pack.** Two posts, referencing objects first:
[`examples/cli/registers_many_types.sh`](https://github.com/winterop-com/dhis2w-fhir/blob/main/examples/cli/registers_many_types.sh) writes `delete-programmes.json`, `delete-types.json`,
and `delete-attribute.json` and posts them in that order in its `cleanup` function.

**How to know it's fixed:** the single-bundle `DELETE` above answers `status: OK` and removes both
objects.

**Verifier:** none yet.

---

### 119. A multi-type `POST /api/metadata?importStrategy=DELETE` answers 500 `Transaction silently rolled back`, naming no object

A delete bundle spanning several types fails as a whole with a 500 whose body
carries no `response`, no `typeReports` and no object, and the transaction is
rolled back entirely. The same objects deleted one by one in the same order all
answer 200. A smaller bundle shows the underlying cause: the DELETE import is
not dependency-ordered (#104), so a referenced object is deleted before the
object that references it and the bundle either fails or commits partially.

**Observed on:** `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and `dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks, admin/district. Not run on `2.41.9.1`.

**Status (2026-09-11):** STILL on all three: `500 "Transaction silently rolled back because it has been marked as rollback-only"` naming no object, and the three-type sub-bundle commits partially (`deleted: 3, ignored: 1` on `2.41.10`).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A data-free DELETE bundle over sections, dataSets, dataElements, categoryCombos, categories and categoryOptions answers `500 "Transaction silently rolled back because it has been marked as rollback-only"` and deletes nothing, while each object deletes singly with 200. The three-type sub-bundle answers `409 WARNING deleted: 3, ignored: 1` (`E4030` on the category) and commits partially.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. A data-free DELETE bundle over sections, dataSets, dataElements, categoryCombos, categories and categoryOptions answers `500 "Transaction silently rolled back because it has been marked as rollback-only"` with no typeReports and deletes nothing, while each object deletes singly with 200. The three-type sub-bundle (one option, one category, one combo) answers `409 WARNING deleted: 2, ignored: 1` (`E4030` on the category) and commits partially.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A data-free DELETE bundle over sections, dataSets, dataElements, categoryCombos, categories and categoryOptions answers `500 "Transaction silently rolled back because it has been marked as rollback-only"` with no typeReports and deletes nothing, while each object deletes singly with 200. The three-type sub-bundle (one combo, one category, two options) answers `409 WARNING deleted: 3, ignored: 1` (`E4030` on the category) and commits partially: the combo and both options are gone while the category that still lists them survives.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A data-free DELETE bundle over sections, dataSets, dataElements, categoryCombos, categories and categoryOptions (eight objects, listed leaves first) answers `500 "Transaction silently rolled back because it has been marked as rollback-only"` with no typeReports, and every object still answers 200; the section, data set and data elements then delete singly with 200. The three-type sub-bundle (one combo, one category, two options) answers `409 WARNING deleted: 3, ignored: 1` (`E4030 "associated with another object: CategoryCombo"` on the category) and commits partially: combo and both options gone, and the surviving category is left with `categoryOptions: []` and `categoryCombos: []`, a disaggregation category with no options (`GET /api/categories/<uid>?fields=id,categoryOptions[id],categoryCombos[id]`); it then deletes singly with 200.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'
# 1. Create a small dependency chain in one CREATE bundle: category options, a category, a category combo,
#    data elements, an organisation unit, a data set with a section (the #23 bundle works for this).
# 2. Delete the same objects in one DELETE bundle, listed in dependency order (leaves first):
curl -s -u $A -H "$H" -X POST "$U/api/metadata?importStrategy=DELETE" -d @delete-bundle.json -w '\nHTTP %{http_code}\n'
# -> HTTP 500 {"httpStatus":"Internal Server Error","httpStatusCode":500,"status":"ERROR",
#              "message":"Transaction silently rolled back because it has been marked as rollback-only"}
# 3. Every object still answers 200 to GET (nothing was deleted).
# 4. Delete the same objects one per request in the same order: 200 for every one.
# 5. A three-type bundle {categoryCombos, categories, categoryOptions} answers 409 WARNING instead, with
#    E4030 "associated with another object: CategoryCombo" on the category, and commits partially:
#    the combo and the option are gone, the category survives.
```

**Expected:** a DELETE bundle is sorted so that referencing objects go first (or the importer refuses with a per-object report), and a failure names the object.

**Actual:** an opaque 500 with total rollback for the larger bundle, and a partially committed 409 for the smaller one.

**Impact:** any cleanup that removes a graph of objects in one post: the example tidy-ups under `examples/`, and `d2w` callers that post a DELETE bundle.

**Workaround in the dhis2w-fhir pack:** the examples delete one object per request in dependency order ([`examples/cli/registers_many_types.sh`](https://github.com/winterop-com/dhis2w-fhir/blob/main/examples/cli/registers_many_types.sh) already does; #104 records the sort-order half).

**Verifier:** none yet.

**How to know it's fixed:** step 2 answers 200 with a `typeReports` list, or a 409 that names the blocking object without committing part of the bundle.

---

### 124. `preheatIdentifier=CODE` does not resolve code-keyed references and names a UID that appears nowhere in the payload

A `/api/metadata` bundle posted with `preheatIdentifier=CODE` and references
written as `{"code":"OU_525"}` — the real root organisation unit's code — is
refused with `E5002 "Invalid reference [fnkdQWy5u83]"`, naming an eleven-character
UID that is in neither the payload nor the instance. The identical bundle with
`{"id":"ImspTQPwCqd"}` and `preheatIdentifier=UID` imports at `200`.

**Observed on:** `dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stack, Sierra Leone seed.

**Status (2026-09-11):** new, from the v43 metadata batch. Observed on `2.43.1`. The v42 run's `preheatIdentifier=CODE` probe carried no cross-references and answered `200`, so it neither confirms nor refutes the behaviour there; not probed on `2.41.10`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `preheatIdentifier=CODE` with `parent:{"code":"OU_525"}` answers ``409 "Invalid reference [zLASozi57hE] (OrganisationUnit) on object W44A probe child [BUOkuIbJwGB] (OrganisationUnit) for association `parent`"`` with `stats.total: 2` for a one-object bundle. The invented UID differs per run, and the same bundle by UID with `preheatIdentifier=UID` answers `200`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. The invented UID in the `E5002` message differs on every run.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `preheatIdentifier=CODE` with `parent:{"code":"OU_525"}` answers ``409 E5002 "Invalid reference [SsYZ3XfeosD] (OrganisationUnit) on object W43P probe child [HZCqeJzss1f] (OrganisationUnit) for association `parent`"`` with `stats.total: 2` for a one-object bundle; `SsYZ3XfeosD` is in neither the payload nor the instance.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, and the first confirmation on v42. `preheatIdentifier=CODE` with `parent:{"code":"OU_525"}` answers ``409 E5002 "Invalid reference [ul2FrQlJlIM] (OrganisationUnit) on object W42E probe child [OPd4Q000Hqb] (OrganisationUnit) for association `parent`"`` with `stats.total: 2` for a one-object bundle; the UID differs per run and answers 404, and the same bundle by UID answers 200. Play `stable-2-42-7` answers the same refusal.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'

# The root organisation unit's code:
curl -s -u $A "$U/api/organisationUnits/ImspTQPwCqd?fields=id,code"
# -> {"code":"OU_525","id":"ImspTQPwCqd"}

curl -s -u $A -H "$H" -X POST "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&preheatIdentifier=CODE" -d '{
  "organisationUnits":[{"name":"probe child","shortName":"probe","openingDate":"2020-01-01",
                        "code":"W4C_PROBE","parent":{"code":"OU_525"}}]}'
# -> 409  E5002 "Invalid reference [fnkdQWy5u83] (OrganisationUnit) on object ... for association `parent`"
#    — fnkdQWy5u83 appears nowhere in the payload and is not the root's UID
#    and the type's `total` count grows by one phantom object

# The same bundle by UID:
curl -s -u $A -H "$H" -X POST "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&preheatIdentifier=UID" -d '{
  "organisationUnits":[{"name":"probe child","shortName":"probe","openingDate":"2020-01-01",
                        "code":"W4C_PROBE","parent":{"id":"ImspTQPwCqd"}}]}'
# -> 200
```

**Expected:** with `preheatIdentifier=CODE`, a reference written as `{"code": ...}` resolves against
the code of an existing object, which is the whole purpose of the parameter.

**Actual:** the reference is not resolved, and the refusal names a UID the caller never sent. The
identifier in the message is not a value a caller can search for, so the error points at nothing.

**Impact:** `preheatIdentifier=CODE` is the documented way to import a bundle authored against
business codes rather than UIDs — the shape any external system produces. On `2.43.1` that path
refuses, and the refusal is unactionable because the UID it names is invented.

**Workaround in this repo:** every bundle this repository posts resolves its references by UID and
sets `preheatIdentifier=UID`; `infra/scripts/seed` resolves codes to UIDs itself before building a
bundle.

**How to know it's fixed:** the first repro answers `200` and the child reads back with
`parent.id = ImspTQPwCqd`.

---

### 149. `POST /api/metadata?dryRun=true` commits the bundle: `dryRun` is not a metadata import parameter, and the importer accepts it without a word

The metadata importer's dry run is `importMode=VALIDATE`; `MetadataImportParams` declares no
`dryRun`. `/api/dataValueSets` and `/api/tracker` do take `dryRun`, so a caller reaching for the
same flag on `/api/metadata` gets an ordinary import: the parameter is ignored, the response looks
like any import report, and the objects are committed. Same family as #130 (`dryRun` on
`/api/dataValues`, also written) and #126 (unknown flags on `/api/maintenance` answered as success).

**Observed on:** `2.42.7` rev `633b694` (local stack), 2026-10-27. Not run on other releases (the
probe writes).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found when a `preheatIdentifier=UID&dryRun=true` probe for #124 left a real organisation unit under the root. The same sweep sent a `dryRun=true` metadata post to play `stable-2-42-7` before this was known; it was refused (409) and stored nothing (see the retest log).

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'
curl -s -u $A -H "$H" -X POST "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&dryRun=true" \
  -d '{"categoryOptions":[{"id":"W42ECatOp06","name":"W42E dryrun co","shortName":"W42E dryrun co","code":"W42E_DRY_CO"}]}'
# 200 status OK, created 1
curl -s -o /dev/null -u $A "$U/api/categoryOptions/W42ECatOp06" -w '%{http_code}\n'
# 200: persisted

# Control: the documented dry run.
curl -s -u $A -H "$H" -X POST "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&importMode=VALIDATE" \
  -d '{"organisationUnits":[{"name":"W42E validate probe","shortName":"W42E validate","openingDate":"2020-01-01","code":"W42E_VALIDATE","parent":{"id":"ImspTQPwCqd"}}]}'
# 200, and /api/organisationUnits?filter=code:eq:W42E_VALIDATE totals 0: nothing persisted
```

**Expected:** an unknown query parameter on an import endpoint is refused (400 naming it), or
`dryRun` is honoured as the alias of `importMode=VALIDATE` it reads as.

**Actual:** `dryRun=true` is dropped and the bundle is committed, with a report indistinguishable
from a validation run's.

**Impact:** a caller that uses `dryRun=true` as a safe preview, the way it works on the data
endpoints, writes to the instance it meant to inspect, production included.

**Workaround in this repo:** none needed in code: the metadata accessors' validate path
(`dhis2w_client.v{41,42,43,44}.metadata`) sends `importMode=VALIDATE`, never `dryRun`.

**How to know it's fixed:** the first request answers 400 or creates nothing, and the second answers 404.

---

### 150. `atomicMode` on `/api/metadata` takes only `ALL` and `NONE`, and silently treats `OBJECT` or any unknown value as `ALL`

The metadata `AtomicMode` enum is `["ALL","NONE"]`; `OBJECT` belongs to the tracker importer's
`TrackerAtomicMode` (`["ALL","OBJECT"]`). `/api/metadata?atomicMode=OBJECT`, and
`atomicMode=bogus`, are accepted without a word and behave exactly like the default `ALL`: one
invalid object fails the whole bundle. `NONE` with an unresolvable reference ends in a Hibernate
flush error rather than an object-level report. The #23 and #27 repros pass `OBJECT` expecting
per-object atomicity, and so does this repository's seed loader.

**Observed on:** `2.42.7` rev `633b694` (local stack, fresh empty databases), 2026-10-27. The
committed v42, v43 and v44 documents all declare `MetadataImportParams.atomicMode` as
`$ref AtomicMode` = `["ALL","NONE"]`, default `ALL`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 fresh-install batch while it ran #23 and #27: a 1611-object bundle with one invalid reference answers `created 0, ignored 1611` under `OBJECT`.

**Repro:**

```bash
U=http://localhost:8080
B='{"dataElements":[{"id":"W42GDe00010","name":"W42GDe00010 atomic probe","shortName":"W42GDe00010","code":"W42GDe00010","valueType":"NUMBER","aggregationType":"SUM","domainType":"AGGREGATE"},{"id":"W42GDe00011","name":"W42GDe00011 atomic probe","shortName":"W42GDe00011","code":"W42GDe00011","valueType":"NUMBER","aggregationType":"SUM","domainType":"AGGREGATE","categoryCombo":{"id":"W42GNoSuch1"}}]}'
curl -gs -u admin:district -X POST -H 'Content-Type: application/json' "$U/api/metadata?atomicMode=OBJECT" -d "$B"
# 409 status ERROR, stats {created 0, ignored 3}, E5002: the valid data element is not created either
curl -gs -u admin:district -X POST -H 'Content-Type: application/json' "$U/api/metadata?atomicMode=bogus" -d "$B"
# identical; no 400 for the unknown value
curl -gs -u admin:district -X POST -H 'Content-Type: application/json' "$U/api/metadata?atomicMode=NONE" -d "$B"
# 409 "org.hibernate.PropertyValueException: not-null property references a null or transient value :
#      org.hisp.dhis.dataelement.DataElement.categoryCombo"
# log: "processing aborted: skipped stage, failing item caused abort. 1 successful and 1 failed items"; nothing created
```

**Expected:** an unknown `atomicMode` value is refused with 400 naming the allowed values (as an
unknown enum value is on `/api/outlierDetection`'s `algorithm`, #13), and `NONE` reports the unresolvable reference on the
object and commits the valid one.

**Actual:** any value other than `NONE` silently means `ALL`, and `NONE` aborts on the flush.

**Impact:** a caller that asks for per-object atomicity with the tracker's spelling gets
all-or-nothing and reads the result as a timing or data problem (the "partial stats" of #27 is this),
and `NONE` does not deliver the partial import it promises when a reference is unresolvable.

**Workaround in this repo:** the seed scripts under `infra/scripts/seed/` and `dhis2w_client.v{41,42,43,44}.legend_sets` pass `atomicMode=ALL` to `/api/metadata`, the mode DHIS2 applies anyway, so nothing reads as per-object atomicity it does not get. Their `/api/tracker` calls keep `OBJECT`, which the tracker importer supports. The seed works because its bundles are valid and `_post_metadata` retries.

**How to know it's fixed:** `atomicMode=bogus` answers 400, and `atomicMode=NONE` creates
`W42GDe00010` and reports `W42GDe00011`.

---

## Metadata reads: filters, field selection and ordering

**Summary.** The metadata read surface accepts queries it does not honour. `rootJunction=OR` is ignored on `/api/metadata`, attribute-value filters need the attribute UID as the property path, a nested `geometry` path is refused, a field that is not on the schema is dropped from `fields=` without a word, a malformed UID answers 405, `DataSet.dataSetElements` comes back in a different order on every request, and the period type of a data set cannot be filtered on at all. A client cannot tell a filter that matched nothing from a filter that was never applied, and cannot diff two reads of the same object.

**Versions affected:** 2.41.10 (5 of 7), 2.42.7 (7 of 7), 2.43.2 (7 of 7), 2.44-SNAPSHOT `c48aedc` (7 of 7). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#21](#21-attribute-value-filters-path-property-is-the-attribute-uid-not-attributevaluesvalue), [#29](#29-apimetadatafilterrootjunctionor-silently-ignores-rootjunction-and-ands-multiple-filters), [#47](#47-metadata-get-with-a-malformed-uid-returns-http-405-instead-of-404), [#48](#48-filtering-on-a-nested-geometry-path-geometrytype-returns-400-unknown-path-property), [#63](#63-datasetdatasetelements-is-serialised-in-a-different-order-on-every-request), [#93](#93-programrules-is-not-a-field-on-the-program-schema-and-fields-drops-it-without-a-word), [#128](#128-filterperiodtypeopvalue-on-apidatasets-answers-400-e1003-for-every-operator-and-spelling-so-the-period-type-cannot-be-filtered-server-side).

### 21. Attribute-value filters: path property is the Attribute UID, not `attributeValues.value`

**STATUS:** split by major (verified 2026-09-07 on `2.41.9.1`, `2.42.6.0`, `2.43.1.0` and the six play channels): `/api/options?filter=attributeValues.value:eq:X` answers 200 with the matching row on v41 only; v42 and v43 answer `400 E1003 Unknown path property`. The UID shorthand `<attrUid>:eq:<value>` is the one filter every release honours, so `OptionSetsAccessor.find_option_by_attribute` keeps it.

**Version split (2026-06-09):** v41 `2.41.8.1` accepts `filter=attributeValues.value:eq:...` with a 200; v42/v43 still reject it with `400 E1003`, so the rejection half is v42/v43-specific. The 2026-05-08 play read-only sweep saw both forms (`attributeValues.attribute.id:eq:<uid>` and `<uid>:!null`) return identical counts on v42/v43 — an inconclusive signal that still needs a re-run against a known-tagged DataElement before the semantics can be called equivalent.

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status per major (local stacks and play, 2026-09-07):** split by major. `2.41.9.1` accepts `attributeValues.value:eq:<value>` with 200 and the right single row; `2.42.6.0` and `2.43.1.0` (local and play, release and snapshot) refuse it with `400 E1003 "Unknown path property: attributeValues.value"`. On every release the UID shorthand `<attrUid>:eq:<value>` answers the same single row, `attributeValues.attribute.id:eq:<uid>` filters on presence only, and the bracket form `attributeValues[<uid>]:eq:<value>` is silently unfiltered on v42/v43 and refused with `E1003` on v41. The STATUS banner above that calls the nested path fixed on v42 and v43 was wrong; the shorthand workaround stays, and `test_bug_21_live_verifier` now asserts the split per major instead of an `xfail`.

**Status (2026-09-11):** PARTIAL, and the premise has moved in both directions since the entry was filed. The nested path `attributeValues.value:eq:` genuinely **filters** on `2.41.10` and `2.41.11-SNAPSHOT` — `/api/options?filter=attributeValues.value:eq:386661006` answers 1 of 49 (`OptVacMes01` / `MEASLES`), `:eq:77656005` answers `OptVacBCG01`, and a bogus value answers `total: 0` — while `2.42.6` and `2.43.1` refuse it `400 E1003`. The bracket form `attributeValues[<uid>]:eq:` is refused `400 E1003 "Unknown path property: attributeValues[<uid>]"` on `2.42.6`, `2.42.7-SNAPSHOT`, all three v41 channels and both v43 play channels; only the local `2.43.1` `/api/options` probe still answers it silently unfiltered, so that difference tracks the endpoint rather than the release. One sharpening the entry does not carry: the attribute **presence** filter works only through `eq` — `attributeValues.attribute.id:!null` is refused `E1003` while `attributeValues.attribute.id:eq:<uid>` on the same path answers. The UID shorthand `<attrUid>:eq:<value>` remains the one filter every release honours, and the workaround stays.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, the v42/v43 behaviour. `attributeValues.value:eq:386661006` answers `400 E1003 "Unknown path property: attributeValues.value"`, the UID shorthand `AtrSNOMED01:eq:386661006` answers only MEASLES, and the bracket form `attributeValues[AtrSNOMED01]:eq:` is silently unfiltered (5 of 5). Presence works only through `attributeValues.attribute.id:eq:` (`:!null` is `E1003`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, the v42 behaviour. `attributeValues.value:eq:386661006` answers `400 E1003`, the UID shorthand `AtrSNOMED01:eq:386661006` answers only MEASLES, and presence works only through `attributeValues.attribute.id:eq:` (`:!null` is `E1003`). The bracket form `attributeValues[AtrSNOMED01]:eq:` is refused `E1003` when it is the only filter, but answers 200 silently unfiltered (5 of 5) when it rides beside `optionSet.id:eq:OsVaccType1`, which is what the endpoint-dependent split in the 2026-09-11 line was measuring (its repro carries the option set filter).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, the v42/v43 behaviour. `/api/options?filter=attributeValues.value:eq:386661006` answers `400 E1003 "Unknown path property: attributeValues.value"` locally and on play 2.43.2, the UID shorthand `AtrSNOMED01:eq:386661006` answers only `OptVacMes01` (MEASLES), and the bracket form `attributeValues[AtrSNOMED01]:eq:386661006` within `OsVaccType1` is silently unfiltered (5 of 5). Presence works only through `attributeValues.attribute.id:eq:AtrSNOMED01` (2 rows); `attributeValues.attribute.id:!null` is `400 E1003`.

**Repro:**

```bash
# Seeded: OptionSet OsVaccType1 with 5 options, each carrying an
# AttributeValue for attribute AttrSnom001 (code SNOMED_CODE).

# Obvious-but-wrong: filter by nested property path. 400.
curl -s -u admin:district -G http://localhost:8080/api/options \
  --data-urlencode 'filter=optionSet.id:eq:OsVaccType1' \
  --data-urlencode 'filter=attributeValues.value:eq:386661006' \
  --data-urlencode 'fields=id,code'
# {"httpStatus":"Bad Request","httpStatusCode":400,"status":"ERROR",
#  "message":"Unknown path property: attributeValues.value","errorCode":"E1003"}

# Actually-works: filter by the attribute's UID used *as the property name*.
curl -s -u admin:district -G http://localhost:8080/api/options \
  --data-urlencode 'filter=optionSet.id:eq:OsVaccType1' \
  --data-urlencode 'filter=AttrSnom001:eq:386661006' \
  --data-urlencode 'fields=id,code'
# {"options":[{"code":"MEASLES","id":"OptVacMes01"}]}

# Plausible-sounding alternatives silently match everything (no filter):
# `attributeValues[AttrSnom001]:eq:386661006` returns all 5 options.
```

**Expected:** `filter=attributeValues.value:eq:X` works the way every
other nested-property filter works — walks into the `AttributeValue`
schema, matches `value` against `X`, filters server-side. Consistent
with `filter=optionSet.id:eq:UID`, `filter=categoryCombo.id:eq:UID`,
etc.

**Actual:** The nested-property-path walk stops at
`attributeValues.value` (E1003). The only server-side filter that
actually matches attribute values is to use the **Attribute's UID** as
the property name — `filter=<attrUid>:eq:<value>`. This is an
undocumented shorthand the DHIS2 query DSL reserves for attribute
filtering; no other DHIS2 filter works this way.

**Impact:** Integration code that wants to reverse-lookup a metadata
object by an external-system code has to (a) know about this shorthand
and (b) first resolve the Attribute's UID from its business code before
it can filter. Raw-URL callers get silent empty results or cryptic
400s; typed accessors have to paper over the surface difference.

**Workaround in this repo:**
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/option_sets.py::OptionSetsAccessor.find_option_by_attribute`
calls `_resolve_attribute_uid(code_or_uid)` first (turns
`SNOMED_CODE` → `AttrSnom001` via `/api/attributes?filter=code:eq:...`)
and then emits the filter as `AttrSnom001:eq:386661006`. The shorthand
is hidden entirely from the caller — who passes the business code as
the API intends.

**Expected upstream fix:**
- Make `filter=attributeValues.value:eq:X` walk the nested property
  the same way every other ref-valued field does. The current "filter
  by the attribute's UID" shorthand can stay as syntactic sugar, but
  the obvious nested-path form should also work.
- Alternatively, at minimum document the UID-as-property-name
  shorthand on `/api/docs` — it's genuinely useful once you know about
  it, but undiscoverable today.

**How to know it's fixed:**
- `curl 'http://localhost:8080/api/options?filter=attributeValues.value:eq:386661006&filter=optionSet.id:eq:OsVaccType1'`
  returns the MEASLES option (and no others) instead of E1003.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_21_live_verifier`

---

### 29. `/api/metadata?filter=...&rootJunction=OR` silently ignores `rootJunction` and ANDs multiple filters

**DHIS2 version:** 2.42.4 (checked against a fresh play42 seed — no special configuration)

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three: two filters with `rootJunction=OR` collapse while the same filters answer per-resource. One channel artefact: `stable-2-43-1` now refuses even a single-filter read with `409 "Unfiltered access to metadata export requires super user or 'F_METADATA_EXPORT' authority."`, which is that channel's configuration rather than the release.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `rootJunction` is ignored and multiple `filter=` always AND: `name:ilike:measles` plus `name:ilike:dose` gives the same 10 hits with `OR` and `AND`, and `name:ilike:measles` plus `code:eq:xxxxx` with `OR` returns only `system`. `/api/dataElements` with `rootJunction=OR` returns 7, locally and on play `dev`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `rootJunction` is ignored and multiple `filter=` always AND on `/api/metadata`: `name:ilike:measles` plus `code:eq:xxxxx` with `OR` returns only `system` (locally and on play), `measles` plus `dose` gives identical counts under `OR` and `AND`, and `/api/dataElements` with the three-filter `OR` returns 7.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `rootJunction` is ignored on `/api/metadata` and multiple `filter=` always AND: `name:ilike:measles` plus `name:ilike:dose` gives the same 10 hits with `OR` and `AND`, and `name:ilike:measles` plus `code:eq:xxxxx` with `OR` returns no resource section (single `measles` filter: 26 hits locally, 59 on play; with the second filter 0 on both). `/api/dataElements` with the three-filter `rootJunction=OR` returns 7 locally (0 with `AND`) and 13 on play.

**Minimal repro:**

```bash
BASE=http://localhost:8080
AUTH="-u admin:district"

# Baseline — ONE filter returns hits as expected.
curl -s $AUTH "$BASE/api/metadata?filter=name:ilike:measles&pageSize=3" | jq 'keys'
# -> ["dataElements", "indicators", "dashboards", ...]  — 25 total hits

# Add a SECOND filter (even a trivial one). Silently zero results.
curl -s $AUTH "$BASE/api/metadata?filter=name:ilike:measles&filter=code:eq:xxxxx&rootJunction=OR&pageSize=3" | jq 'keys'
# -> ["system"]   — every resource section is empty

# Three filters, any rootJunction value:
curl -s $AUTH "$BASE/api/metadata?filter=id:eq:measles&filter=code:eq:measles&filter=name:ilike:measles&rootJunction=OR&pageSize=3" | jq 'keys'
# -> ["system"]   — zero hits, regardless of rootJunction=AND|OR|omitted

# Same filter set against the PER-RESOURCE endpoint honours rootJunction correctly:
curl -s $AUTH "$BASE/api/dataElements?filter=id:eq:measles&filter=code:eq:measles&filter=name:ilike:measles&rootJunction=OR&pageSize=3" | jq '.dataElements | length'
# -> 3   — rootJunction=OR works on /api/<resource> endpoints
```

**Expected:** `/api/metadata` applies each `filter=` expression to every enabled resource section, combining them with `rootJunction=AND|OR` the same way `/api/<resource>` does. Documented behavior for per-resource endpoints is that multiple filters compose; `/api/metadata` should be the cross-resource version of the same contract.

**Actual:** Adding a second `filter=` to `/api/metadata` returns zero hits across every resource section. `rootJunction` has no effect (AND, OR, or omitted all produce the same empty result). The parameter is accepted silently — no 400, no warning in the response envelope.

**Impact:** Callers that want OR across match axes (e.g. "UID OR code OR name contains X") can't compose it in one call. The workaround is `N` HTTP round-trips (one `filter=` per axis) merged client-side with UID dedup, which is what `Dhis2Client.metadata.search` does in this repo (see `packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/metadata.py::MetadataAccessor.search`).

**Workaround in this repo:**
`MetadataAccessor.search` fans out `len(_SEARCH_FIELDS)` concurrent `/api/metadata?filter=<field>:ilike:<q>` calls (one per match axis: `id`, `code`, `name`), each with a single filter so DHIS2 returns real hits. Results merge into one `SearchResults` model with `(resource, uid)` dedup. When `rootJunction` lands on `/api/metadata`, the fanout collapses back to one call + cleanup of `_SEARCH_FIELDS` + `_merge_search_results`.

**Where:** `GET /api/metadata` with two or more `filter=` query params + `rootJunction=OR`.

**Expected upstream fix:**
- `/api/metadata` honours `rootJunction=AND|OR` identically to `/api/<resource>`.
- Multiple `filter=` params compose (AND by default, OR when `rootJunction=OR`).

**How to know it's fixed:**
- The three-filter repro above returns non-zero hits matching at least one of the `id` / `code` / `name` conditions.
- `rootJunction=AND` returns only the intersection (as per-resource endpoints already do), `rootJunction=OR` returns the union.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_29_live_verifier`

---

### 47. metadata get with a malformed UID returns HTTP 405 instead of 404

**Observed on:** DHIS2 `2.42.6-SNAPSHOT` (`play.im.dhis2.org/dev-2-42`).

**Status (2026-09-07):** unchanged: `2.41.9.1` (both v41 channels) answers the correct 404, `2.42.6` and `2.43.1` (release and snapshot) answer 405.

**Status (2026-09-11):** v42/v43-only. On `2.41.10` every malformed shape answers a clean `404 E1005 "DataElement with id <x> could not be found."` — `a`, `ab`, `abc`, `abcdefghijkl`, `1bcdefghijk`, `ab-cd` and the valid-length `abcdefghijk` alike — with no 405 anywhere, while `2.42.6` and `2.43.1` still answer `405 "Request method 'GET' is not supported"` for a short UID and `404 E1005` for an 11-character one.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `a`, `abc`, `abcdefghijkl` and `ab-cd` answer `405 "Request method 'GET' is not supported"` locally and on play `dev`, and `abcdefghijk` answers `404 E1005`. New on 2.44, the digit-first 11-character `1bcdefghijk` answers `400 "Value '1bcdefghijk' is not valid for path parameter uid..."`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `a`, `abc`, `abcdefghijkl` and `ab-cd` answer `405 "Request method 'GET' is not supported"` locally and on play, while `abcdefghijk` and the digit-first `1bcdefghijk` answer `404 E1005`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, with one shape change. `a`, `ab`, `abc`, `abcdefghijkl` and `ab-cd` answer `405 "Request method 'GET' is not supported"` locally and on play, and `abcdefghijk` answers `404 E1005`. The digit-first 11-character `1bcdefghijk` answers `400 "Value '1bcdefghijk' is not valid for path parameter uid. UID must be an alphanumeric string of 11 characters starting with a letter..."` instead of `404 E1005`, the behaviour first recorded on 2.44: the UID regex runs on 11-character segments on 2.43.2 as well, while shorter and longer ones still fall through to 405.

**Repro:**

```bash
# Wrong-length id (not exactly 11 chars) -> 405:
curl -s -u admin:district 'https://play.im.dhis2.org/dev-2-42/api/dataElements/abc' \
  -o /dev/null -w '%{http_code}\n'        # 405  "Request method 'GET' is not supported"
# Correctly-shaped (11 chars) but missing -> clean 404:
curl -s -u admin:district 'https://play.im.dhis2.org/dev-2-42/api/dataElements/abcdefghijk' \
  -o /dev/null -w '%{http_code}\n'        # 404  E1005 "... could not be found."
```

**Expected:** a malformed UID returns the same clean `404` / `E1005` (or a `400` "invalid UID") as a well-formed-but-missing one.

**Actual:** any path segment that isn't exactly 11 chars fails the by-id mapping's length constraint and falls through to the collection POST handler, yielding `405 "Request method 'GET' is not supported"` — which misleads the caller into thinking GET is unsupported. The discriminator is length-only (11 chars), not the UID regex, so a digit-first 11-char value still routes to a clean 404.

**Impact:** `d2w metadata get <type> <bad-uid>` surfaces `DHIS2 API error (405): Request method 'GET' is not supported` for a simple typo'd/truncated UID, reading as "this command is broken".

**Workaround in this repo:** `d2w metadata get` pre-validates the UID shape (`[A-Za-z][A-Za-z0-9]{10}`) and fails locally with "not a valid DHIS2 UID" before any request is sent — `packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/metadata/cli.py`.

**How to know it's fixed:** `GET /api/dataElements/abc` returns `404`/`E1005` (or a `400` invalid-UID) instead of `405`.

**Verifier:** none yet.

---

### 48. Filtering on a nested `geometry` path (`geometry.type`) returns `400 Unknown path property`

**Observed on:** v42 (`https://play.im.dhis2.org/dev-2-42`), 2026-06-23. Almost certainly cross-major.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three: `400 E1003 "Unknown path property: geometry.type"`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `filter=geometry.type:eq:Point` answers `400 E1003 "Unknown path property: geometry.type"`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `filter=geometry.type:eq:Point` answers `400 E1003 "Unknown path property: geometry.type"`, locally and on play.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `/api/organisationUnits?filter=geometry.type:eq:Point` answers `400 E1003 "Unknown path property: geometry.type"` locally and on play 2.43.2.

**Repro:**
```
curl -s -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/organisationUnits?filter=geometry.type:eq:Point&fields=id,name&pageSize=3'
```

**Expected:** either the filter is honoured (return org units whose GeoJSON geometry is a `Point`), or it is ignored — consistent with how object-association paths like `categoryCombo.name` filter.

**Actual:** `400` — `Unknown path property: geometry.type`. The embedded GeoJSON `geometry` object is not a queryable property path, unlike association references (`categoryCombo.name`, `parent.name`) which do filter. `attributeValues.*` and `translations.*` behave the same way.

**Impact:** any caller that compiles a field path to a DHIS2 `filter=` clause must know that some dotted paths are filterable (associations) and some are not (embedded value objects), or the request 400s. There is no obvious signal in `/api/schemas` distinguishing the two.

**Workaround in this repo:** the d2ql planner treats a configurable set of field roots as non-pushable (`geometry`, `attributeValues`, `translations`) — predicates touching them stay local and run in the engine over the fetched rows instead of being pushed to `filter=`. See `SourceCapabilities.non_pushable_paths` (`packages/dhis2w-ql/src/dhis2w_ql/engine/plan.py`) and `Dhis2DataSource.capabilities` (`packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/query/datasource.py`).

**How to know it's fixed:** the repro returns `200` (filter honoured or ignored), at which point `geometry` can be removed from `non_pushable_paths`.

---

### 63. `DataSet.dataSetElements` is serialised in a different order on every request

`GET /api/dataSets?fields=dataSetElements[...]` returns the same data set's members in a
different order each time it is called. `DataSet.dataSetElements` is a Java `Set` with no
sort-order column behind it, so the serialised order is whatever the hash iteration order
happens to be for that request. Sections are unaffected - `DataSet.sections` and
`Section.dataElements` both carry a real sort order and come back stable - and so are
`ProgramStage.programStageDataElements`, which have a `sortOrder`.

**Observed on:** v42 (`play.im.dhis2.org/dev-2-42`, `2.42.6-SNAPSHOT`, 2026-08-02). The field
is a `Set` on all of v41/v42/v43.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three, and wider than the v43-specific grouping implies: four identical `dataSetElements` reads gave four orders on `2.43.1`, six gave six on `2.42.6` and six gave six on `2.41.10`, while `sections[dataElements]` is byte-identical on all three. The Index lists the entry with the cross-major ones for that reason.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Five identical `dataSetElements` reads of `BfMAe6Itzgt` gave five orders locally and on play `dev`, while `sections[dataElements]` was byte-identical across three reads.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Six identical `dataSetElements` reads of `BfMAe6Itzgt` gave six orders locally (three of three on play), while `sections[id,dataElements[id]]` was byte-identical across three reads.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Five identical `dataSetElements` reads of `BfMAe6Itzgt` (31 members) gave five different orders locally and four reads gave four orders on play 2.43.2, while `sections[id,dataElements[id]]` was byte-identical (same md5) across three reads.

**Repro:**

```bash
# Four identical requests, four different orders:
for i in 1 2 3 4; do
  curl -s -u admin:district \
    'https://play.im.dhis2.org/dev-2-42/api/dataSets.json?filter=id:eq:YFTk3VdO9av&fields=dataSetElements%5BdataElement%5Bid%5D%5D&paging=false' \
    | python3 -c "import sys,json;print([e['dataElement']['id'] for e in json.load(sys.stdin)['dataSets'][0]['dataSetElements']][:4])"
done
# ['jVDAvs6kIAP', 'USBq0VHSkZq', 'f7n9E0hX8qk', 'Vp12ncSU1Av']
# ['f7n9E0hX8qk', 'lXolhoWewYH', 'eY5ehpbEsB7', 'r6nrJANOqMw']
# ['lXolhoWewYH', 'Ix2HsbDMLea', 'f7n9E0hX8qk', 'r6nrJANOqMw']
# ['FTRrcoaog83', 'LjNlMTl9Nq9', 'USBq0VHSkZq', 'MSZuQ1mTsia']

# The section-based ordering, by contrast, is stable across the same four calls:
curl -s -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/dataSets.json?filter=id:eq:BfMAe6Itzgt&fields=sections%5Bid,dataElements%5Bid%5D%5D&paging=false'
```

**Expected:** a deterministic order - either a real `sortOrder` on the join (which the data
entry app clearly needs anyway for an unsectioned data set) or, failing that, a stable
tie-break such as the data element UID.

**Actual:** hash iteration order, which changes per request even against an unchanged data set.

**Impact:** any tool that renders a data set's data elements in wire order produces different
output on every run, which defeats content-addressed caching and makes a committed artifact
churn for no reason. It also makes two separate reads of the same data set disagree with each
other, so a document generated from one read cannot reference the other by position.

**Workaround in the dhis2w-fhir pack:** `_data_set_source` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py) sorts the mapped members by name and UID
before building the questionnaire projection. That makes `d2w fhir generate questionnaires`
byte-stable across runs and lets `d2w fhir generate examples` - a separate fetch - answer the
questionnaire's items in the questionnaire's own order, which the FHIR validator requires
(`QuestionnaireResponse: Structural Error: items are out of order`). Section membership is
joined by UID and keeps the section's own sort order.

**How to know it's fixed:** four consecutive `GET /api/dataSets?fields=dataSetElements[...]`
calls against an unchanged data set return the members in the same order.

**Verifier:** none yet.

---

### 93. `programRules` is not a field on the Program schema, and `fields=` drops it without a word

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`), reading a program's
business logic for the FHIR questionnaire target.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: `programRules` is not on the Program schema and `fields=programRules[...]` is dropped without a word, while `programRuleVariables[...]` answers.

**Status (2026-09-11):** STILL on all three and on every play channel: `programRules` is dropped with no 400 and no warning.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `fields=id,programRules[id,name]` answers `200` with `{"id":"IpHINAT79UW"}` only, while `programRuleVariables[id]` answers, and the schema declares only `programRuleVariables`. On 2.44 this list read is answered by the Gist engine (#136), which drops the unknown field just as silently.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. `fields=id,programRules[id,name]` answers `200` with `{"id":"IpHINAT79UW"}` only, on the list and on the item read, while the schema declares only `programRuleVariables`; `/api/programRules?filter=program.id:eq:IpHINAT79UW` holds 3 rules. The `programRules` list answer carries no `"gist": true` marker while the `programRuleVariables[id]` one does, so the drop happens on both read engines.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `fields=id,programRules[id,name]` answers `200` with `{"id":"IpHINAT79UW"}` only, on the item and the list read and on play, while `programRuleVariables[id]` answers and the schema declares only `programRuleVariables`; `/api/programRules?filter=program.id:eq:IpHINAT79UW` holds 3 rules.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `fields=id,programRules[id,name]` answers `200` with `{"id":"IpHINAT79UW"}` only, on the list read (every program, id only) and the item read, locally and on play; `programRuleVariables[id]` answers two variables, `/api/programRules?filter=program.id:eq:IpHINAT79UW` holds 3 rules, and the schema declares only `programRuleVariables`.

**Repro:**

```bash
# programRuleVariables IS a collection on Program and answers as one.
curl -s -u admin:district -g \
  "http://localhost:8080/api/programs?fields=id,programRuleVariables[id,name]&paging=false"
# -> {"programs":[{"programRuleVariables":[{"name":"hemoglobin","id":"omrL0gtPpDL"}, ...],"id":"lxAQ7Zs9VYR"}, ...]}

# programRules is asked for the same way and is simply absent from the answer - no 400,
# no warning, no empty collection. The key is not there at all.
curl -s -u admin:district -g \
  "http://localhost:8080/api/programs?fields=id,programRules[id,name,condition]&paging=false"
# -> {"programs":[{"id":"PrAncCare01"},{"id":"lxAQ7Zs9VYR"}, ...]}

# The schema confirms it: programRuleVariables is declared, programRules is not.
curl -s -u admin:district -g \
  "http://localhost:8080/api/schemas/program.json?fields=properties[fieldName,propertyType]" \
  | grep -o '"fieldName":"programRule[A-Za-z]*"'
# -> "fieldName":"programRuleVariables"
```

**Expected:** either both halves of a program's rule engine hang off the program (a
`ProgramRule` names exactly one program, and `ProgramRuleVariable` does too), or asking for
an undeclared field is refused rather than silently dropped.

**Actual:** the two halves are asymmetric - the variables ride the program, the rules do
not - and a `fields=` selector naming an undeclared collection answers 200 with the key
missing. A caller who did not check the schema believes the program holds no rules.

**Impact:** the rules cost a request of their own, so reading a program's business logic is
two reads where it looks like one. Worse, the silent drop makes the mistake invisible: the
first version of this repository's fetch asked for `programRules[...]` on the program
projection, got a clean 200 for every program, and concluded the instance held no program
rules at all.

**Workaround in the dhis2w-fhir pack:** `_PROGRAM_RULE_VARIABLE_FIELDS` rides the program projection
and `_fetch_program_rules` reads `/api/programRules` unfiltered in one further request; see
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py). The rules are then indexed by
`program[id]` and carried onto every form that program publishes.

---

### 128. `filter=periodType:<op>:<value>` on `/api/dataSets` answers `400 E1003` for every operator and spelling, so the period type cannot be filtered server-side

**Observed on:** `dhis2/core:2.41.10.0`, `2.42.6.0` and `2.43.1.0` (all three local stacks,
`admin:district`). The wire value the list endpoint returns is the plain string `Monthly`.

**Status (2026-09-11):** new, from the overnight live run. **[STILL]** on `2.41.10.0`, `2.42.6.0`
and `2.43.1.0`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `periodType:eq:Monthly`, `:eq:MONTHLY`, `:in:[Monthly]` and `:like:Month` all answer `400 E1003 "Unable to parse ... to PeriodType"`; the schema still says `propertyType: TEXT, klass: org.hisp.dhis.period.PeriodType`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, with a different refusal. `periodType:eq:Monthly`, `:eq:MONTHLY`, `:in:[Monthly]` and `:like:Month` all answer ``400 "Type class org.hisp.dhis.period.PeriodType is not compatible with provided filter value: `Monthly`"`` with no `errorCode`, locally and on play `dev` rev `1de7caa`. The schema still says `propertyType: TEXT, klass: org.hisp.dhis.period.PeriodType`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `periodType:eq:Monthly`, `:eq:MONTHLY`, `:in:[Monthly]` and `:like:Month` all answer `400 E1003 "Unable to parse ... to PeriodType"` (locally and on play); the schema still says `propertyType: TEXT, klass: org.hisp.dhis.period.PeriodType`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `periodType:eq:Monthly`, `:eq:MONTHLY`, `:in:[Monthly]` and `:like:Month` all answer ``400 E1003 "Unable to parse `<value>` to `PeriodType`."`` locally, and `:eq:Monthly` the same on play 2.43.2; the schema still says `propertyType: TEXT, klass: org.hisp.dhis.period.PeriodType`. The 2.44 `c48aedc` wording ("Type class ... is not compatible") is not on 2.43.2.

**Repro (against any seeded instance):**

```bash
U=http://localhost:8080

# The property as the list endpoint returns it.
curl -su admin:district "$U/api/dataSets?fields=id,periodType&pageSize=2" | jq -c '.dataSets'
# [{"id":"BfMAe6Itzgt","periodType":"Monthly"},{"id":"TuL8IOPzpHh","periodType":"Monthly"}]

# The same value handed back as a filter, in every spelling and with every operator.
for f in 'periodType:eq:Monthly' 'periodType:eq:MONTHLY' 'periodType:in:[Monthly]' 'periodType:like:Month'; do
  curl -su admin:district "$U/api/dataSets?fields=id&pageSize=1&filter=$f" | jq -c '{httpStatusCode,errorCode,message}'
done
# {"httpStatusCode":400,"errorCode":"E1003","message":"Unable to parse `Monthly` to `PeriodType`."}
# ... the same for MONTHLY, [Monthly] and Month

# The schema declares the property as TEXT but binds it to the PeriodType class.
curl -su admin:district "$U/api/schemas/dataSet?fields=properties%5Bname,propertyType,klass,simple%5D" \
  | jq -c '.properties[] | select(.name=="periodType")'
# {"name":"periodType","propertyType":"TEXT","klass":"org.hisp.dhis.period.PeriodType","simple":false}
```

**Expected.** A property the list endpoint renders as a string, and the schema types as `TEXT`,
accepts that string back as a filter value: `filter=periodType:eq:Monthly` returns the monthly
data sets.

**Actual.** The filter parser hands the value to the `PeriodType` class instead of comparing the
rendered string, and no spelling satisfies it: the name the API itself emits, the upper-case
enum spelling, the `in` list form and a `like` substring all answer `400 E1003`. There is no
server-side way to select data sets by period type.

**Impact.** Any caller that needs "the monthly data sets" (a data value importer choosing a
target, a form builder, a test picking an aggregate target) has to page through every data set
and match `periodType` client-side.

**Workaround applied in this repo:** the live tests in `packages/dhis2w-cli/tests/test_cli_aggregate_integration.py`,
`test_cli_analytics_integration.py`, and `tests/test_mcp_aggregate_integration.py` and
`test_mcp_analytics_integration.py` in the [`dhis2w-mcp`](https://github.com/winterop-com/dhis2w-mcp) pack, list data sets with `periodType` in `fields` and match the
value in Python.

**How to know it's fixed:** `filter=periodType:eq:Monthly` answers 200 with the monthly data sets
on every major.

---

## Metadata write validation: names, codes and references

**Summary.** Metadata writes are validated unevenly. Whitespace-padded and comparison-character names are stored and served verbatim, an empty-string `code` is stored as absent, `Option.code` is required where its sibling `CategoryOption.code` is optional, the `categorys` property is dropped silently, and a program stage can exist with no program. Data that the API accepted becomes data that later reads, filters and exports cannot handle.

**Versions affected:** 2.41.10 (5 of 6), 2.42.7 (6 of 6), 2.43.2 (6 of 6), 2.44-SNAPSHOT `c48aedc` (6 of 6). Not retested or inconclusive: 1 on 2.41.10. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#4g](#4g-dhis2-accepts-whitespace-abusive-values-for-name-shortname-and-code-on-metadata-create), [#34](#34-v43-categorycombocategorys-legacy-alias-dropped--wire-writes-silently-no-op-without-categories), [#65](#65-optioncode-is-required-while-its-sibling-categoryoptioncode-is-optional-and--counts-as-missing), [#66](#66-an-empty-string-code-is-silently-stored-as-absent-rather-than-kept-or-rejected), [#110](#110-a-program-stage-can-exist-with-program-null), [#111](#111-metadata-name-fields-store-comparison-characters-literally-and-serve-them-unescaped).

### 4g. DHIS2 accepts whitespace-abusive values for `name`, `shortName`, and `code` on metadata create

**Observed on:** DHIS2 `2.42.4`. Confirmed against `TrackedEntityType` and `DataElement`; pattern appears consistent across metadata types.

**Status per major (local stacks, 2026-09-07):** STILL on all three: `POST /api/trackedEntityTypes` with a leading-space, multi-space `name`, `shortName` and `code` answers 201 and reads back byte for byte.

**Status (2026-09-11):** STILL on all three. On `2.41.10` the `trackedEntityTypes` schema carries no `shortName` property at all, so only `name` and `code` were probed there; both round-trip byte for byte.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `POST /api/trackedEntityTypes` and `POST /api/dataElements` with leading, trailing and repeated spaces in `name`, `shortName` and `code` answer 201, and the values read back byte for byte.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `POST /api/trackedEntityTypes` and `POST /api/dataElements` with leading, trailing and repeated spaces in `name`, `shortName` and `code` answer 201, and the values read back byte for byte.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `POST /api/trackedEntityTypes` and `POST /api/dataElements` with leading, trailing and repeated spaces in `name`, `shortName` and `code` answer 201, and the values read back byte for byte (`' W43E space  hello     workd'`, `'  W43E ugly   '`, `'  W43E CODE  WITH   SPACES  '`).

**Repro:**

```bash
# Leading/trailing spaces + multiple consecutive spaces in name, shortName, code.
curl -s -u admin:district -X POST http://localhost:8080/api/trackedEntityTypes \
  -H 'Content-Type: application/json' \
  -d '{"name":" space  hello     workd","shortName":"  ugly   ","code":"  CODE  WITH   SPACES  "}'
# -> 201 Created, uid=N00MYHinQ3r

# Read it back — values persisted verbatim:
curl -s -u admin:district http://localhost:8080/api/trackedEntityTypes/N00MYHinQ3r?fields=name,shortName,code
# {
#   "name": " space  hello     workd",
#   "shortName": "  ugly   ",
#   "code": "  CODE  WITH   SPACES  "
# }
```

Same behaviour on `DataElement` (`name`, `shortName`, `code`). No trimming, no collapsing of consecutive whitespace, no validation error.

**Expected:** DHIS2 should either trim + collapse whitespace before persisting (what 99% of real-world use cases want), or reject the input with a `validation_error` pointing at the affected field. `name` / `shortName` are user-facing labels that end up in dropdowns, reports, analytics dimension headers — leading spaces break sort order, extra whitespace breaks equality checks, trailing spaces make dashboards look broken. `code` is even worse: `code` is often used as a stable lookup key, and `"  FOO  "` does NOT match `"FOO"` in a filter `code:eq:FOO`.

**Actual:** Values persist byte-for-byte. Downstream callers end up either doing client-side trimming (fragile — you have to know every place where a user-typed name reaches DHIS2) or writing defensive filters like `code:like:%FOO%` that lose the point of an exact-match lookup.

**Impact:**
- Reports and dropdown menus render junk names with obvious formatting problems.
- Metadata-import scripts that copy-paste values from spreadsheets silently introduce whitespace bugs.
- `d2w metadata list <resource> --filter "code:eq:FOO"` fails to find objects whose `code` is actually ` FOO ` in the DB.
- No way to audit whitespace-corrupted values after the fact without a full-table scan + regex.

**Workaround in this repo:** None at the CLI/MCP layer — we pass user input through verbatim. Client-side validation in `dhis2w-core` could reject whitespace-abusive values before the POST, but that would diverge from DHIS2's actual constraints (it'd reject inputs DHIS2 itself accepts).

**How to know it's fixed:** The first repro POST either 400s with a validation error OR the read-back shows trimmed + collapsed values ("space hello workd", "ugly", "CODE WITH SPACES").

---

### 34. v43: `CategoryCombo.categorys` legacy alias dropped — wire writes silently no-op without categories

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:43` from Docker Hub, `make dhis2-run DHIS2_VERSION=v43`). Login as `admin/district`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: `categorys` answers 201 and the combo reads back with `categories: []`.

**Status (2026-09-11):** STILL on all three, and wider than the v43-specific grouping implies: `2.41.10` and `2.42.6` drop `categorys` exactly as `2.43.1` does (`201`, then `{"categories":[]}` on read-back, with the correct spelling working), so the entry's premise that v42's wire accepted the alias holds on no pinned release. The Index lists it with the cross-major entries for that reason; the body stays in the section naming where it was first observed.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `POST /api/categoryCombos` with `categorys:[{"id":"Qzh0MSUx4RM"}]` answers `201` and reads back `{"categories":[],"categoryOptionCombos":0}`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `POST /api/categoryCombos` with `categorys:[{"id":"W42ECateg02"}]` answers `201` and reads back `{"categories":[],"categoryOptionCombos":[]}`; the `categories` spelling persists the category and its option combo. Because the key is dropped, the reference is never validated: the same payload naming a category that does not exist also answers 201.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `POST /api/categoryCombos` with `categorys:[{"id":"CatFhirEsc1"}]` answers `201` and reads back `{"categories":[],"categoryOptionCombos":0}`; the same payload spelled `categories` reads back one category and 3 category option combos, and that combo later deletes with a plain 200.

**Repro (against any v43 instance):**

```bash
# Pick an existing Category UID for the wire payload.
CAT=$(curl -sf -u admin:district 'http://localhost:8080/api/categories?fields=id&pageSize=1' \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['categories'][0]['id'])")

# Create a CategoryCombo using the misspelled `categorys` field (the
# spelling the dhis2-core internal `Schema` exposed for years and the
# v42 wire accepted as an alias).
curl -sf -u admin:district -X POST 'http://localhost:8080/api/categoryCombos' \
  -H 'Content-Type: application/json' \
  -d "{\"name\":\"DemoComboKategorys\",\"dataDimensionType\":\"DISAGGREGATION\",\"skipTotal\":false,\"categorys\":[{\"id\":\"$CAT\"}]}"
# {"httpStatus":"Created", ..., "uid":"<NEWUID>"}

# Read the just-created combo back. The categories list is empty —
# the misspelled field was silently dropped.
curl -sf -u admin:district "http://localhost:8080/api/categoryCombos/<NEWUID>?fields=id,categories%5Bid%5D"
# {"id":"<NEWUID>","categories":[]}

# Same payload with the corrected `categories` spelling persists fine.
```

**Expected:** Either the v43 wire still accepts `categorys` as an alias for `categories` (the v42 behavior — `/api/schemas/categoryCombo` reports `fieldName='categories'` but writes were lenient), or the POST 400s on the unknown field. The current "201 Created + persisted but empty" combination has the worst possible UX — clients believe the create succeeded but the resulting combo is functionally broken (no cross-product → empty `CategoryOptionCombos` table → data entry against the combo silently fails downstream).

**Actual:** v43 strictly maps the wire JSON against `Schema.fieldName`, which reports `categories` for `CategoryCombo.category`. v42 had a backwards-compat alias that accepted `categorys` (the historical misspelling DHIS2 carried in some places); v43 dropped the alias without warning. Same combo created with `categorys` on v43 has zero categories and zero COCs, so any downstream lookup that needs the cross-product (data entry, analytics, viz pivots that reference the combo) fails opaquely. A freshly-built CategoryCombo on v43 therefore needs the corrected wire field name before it's actually usable.

**Impact:** Any client built against the v42 wire shape that uses `categorys` for create / update will silently produce empty combos on v43. Affects: this repo's `Dhis2Client.category_combos.create` (fixed in this PR by switching to `categories`); also the `_VIZ_FIELDS` / `_CO_FIELDS` field selectors (`categorys[id]` returns nothing on v43 — corrected to `categories[id]`); likely any third-party tooling that referenced the misspelled field directly.

**Workaround in this repo:** All write payloads + read field selectors now use `categories`. See `packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/category_combos.py` + `category_combo_builder.py` + `category_options.py`.

**How to know it's fixed:** `POST /api/categoryCombos` with `{"categorys": [{"id": "..."}]}` either persists the categories list (alias re-instated) or fails with a 400 / unknown-property error on v43.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_34_v43_categorys_alias_silently_dropped`, `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_34_workaround_uses_categories_payload`, `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_34_v43_live_categorys_alias_silently_dropped`

---

### 65. `Option.code` is required while its sibling `CategoryOption.code` is optional, and `""` counts as missing

Two classes that model the same idea - a named value inside a set - disagree on
whether the code is mandatory. `Option` rejects both an absent code and an empty
one with the same error; `CategoryOption` accepts either.

**Observed on:** DHIS2 2.43 (`dhis2/core:2.43.1.0`, 2026-08-06).

**Status per major (local stacks, 2026-09-07):** STILL on all three: an `Option` without `code`, or with `code: ""`, is refused identically with `E4000 "Missing required property code"`, while a `CategoryOption` without `code` is accepted.

**Status (2026-09-11):** STILL on all three: `E4000 "Missing required property `code`"` for an `Option`, `created: 1` for a `categoryOption` written the same way.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An `Option` with no `code` and one with `code: ""` are both refused with the identical ``409 E4000 "Missing required property `code`"``, while a `CategoryOption` with no code imports `created: 1`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An `Option` with no `code` and one with `code: ""` are both refused with the identical ``409 E4000 "Missing required property `code`"``, while a `CategoryOption` with no code imports `created: 1`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An `Option` with no `code` and one with `code: ""` are both refused with the identical ``409 E4000 "Missing required property `code`"`` (`ignored: 1`), while a `CategoryOption` with no code imports `created: 1`. `/api/schemas/option` marks `code` `required: true`, `/api/schemas/categoryOption` marks it `required: false`.

**Repro:**

```bash
# Option with no code at all -> rejected
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT' \
  -d '{"options":[{"id":"OptNoCode01","name":"No code","sortOrder":9,"optionSet":{"id":"<setUid>"}}]}'
# ... "errorCode":"E4000","message":"Missing required property `code`"

# Same option with an EMPTY code -> rejected identically
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT' \
  -d '{"options":[{"id":"OptNoCode01","name":"No code","code":"","sortOrder":9,"optionSet":{"id":"<setUid>"}}]}'
# ... "errorCode":"E4000","message":"Missing required property `code`"

# CategoryOption with no code -> accepted
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT' \
  -d '{"categoryOptions":[{"id":"CoNoCode001","name":"No code","shortName":"No code"}]}'
# {"stats":{"created":1,...}}
```

**Expected:** the two classes agree, or the asymmetry is documented. Both are
`IdentifiableObject`s whose `code` is nullable in the schema.

**Actual:** `code` is mandatory on `Option` only, and the importer treats `""` as
absent rather than as a present-but-empty value, so there is no way to create an
option carrying an empty code.

**Impact:** any consumer with a fallback for "this option has no code" cannot be
exercised against an instance DHIS2 built - the state is unreachable. In this repo
the FHIR terminology emitter's uncoded-option fallback (`code_or_uid(option.code,
option.uid)`) and the `code is empty` defect string in `describe_code_defect` are
both nets for metadata that arrived some other way, not paths a seeded instance
reproduces.

**Workaround in this repo:** the local seed carries the uncoded and empty-coded
shapes on a `CategoryOption` instead, where DHIS2 accepts them. See
`infra/scripts/seed/fhir_variations.py`.

**Verifier:** none yet.

---

### 66. An empty-string `code` is silently stored as absent rather than kept or rejected

Where a class does accept `code: ""`, the importer neither preserves the empty
string nor rejects it - it normalises it to NULL, and reports success.

**Observed on:** DHIS2 2.43 (`dhis2/core:2.43.1.0`, 2026-08-06).

**Status per major (local stacks, 2026-09-07):** STILL on all three: `code: ""` on a category option answers 201 and reads back with no `code` at all.

**Status (2026-09-11):** STILL on all three: `code: ""` is stored as absent, no key on read-back, and nothing in the import summary says so.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A category option with `code: ""` imports `created: 1` and reads back with no `code` key at all. The import summary says nothing about it.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A category option with `code: ""` imports `created: 1` and reads back with no `code` key at all; the import summary says nothing about it.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A category option with `code: ""` imports `200 created: 1` with no error report and reads back `{"name":"W43E empty code","id":"W43ECatOp04"}` with no `code` key.

**Repro:**

```bash
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=OBJECT' \
  -d '{"categoryOptions":[{"id":"CoEmpty0001","name":"Empty code","shortName":"Empty code","code":""}]}'
# {"stats":{"created":1,"updated":0,"deleted":0,"ignored":0,"total":1}}

curl -s -u admin:district 'http://localhost:8080/api/categoryOptions/CoEmpty0001?fields=id,name,code'
# {"name":"Empty code","id":"CoEmpty0001"}      <- no `code` key at all
```

**Expected:** either the empty code round-trips as `""`, or the write is rejected
the way `Option` rejects it (see #62).

**Actual:** the write succeeds, reports `created: 1`, and the code is silently
dropped. A caller that wrote `""` and reads back gets an object with no code, with
nothing in the import summary saying so.

**Impact:** "code absent" and "code empty" are indistinguishable on the wire, so a
consumer cannot tell a deliberate blank from a never-set one, and any validation
that reports on empty codes is unreachable against a DHIS2-built instance.

**Workaround in this repo:** none needed - the FHIR validation sweep treats an
absent code as absent, which is what the wire reports. The `code is empty` branch
of `describe_code_defect` is retained as a net for metadata written directly to the
database. Recorded so the retained branch is discoverable rather than mysterious.

**Verifier:** none yet.

---

### 110. A program stage can exist with `program: null`

**Observed on:** DHIS2 `2.43.2-SNAPSHOT` (`play.im.dhis2.org/dev-2-43`), login `admin/district`.

**Status (2026-09-07):** a property of the play database's content, not of the release. `programStages/VgsOuy9mXyZ` exists on `dev-2-43` and on `stable-2-43-1` (both answer the program-less body and the 29-versus-28 count); the local Sierra Leone seed on `2.43.1.0` has zero orphan stages. The entry can only be re-verified where such a stage exists.

**Status (2026-09-11):** INCONCLUSIVE on all three: no orphan stage exists on any of the three seeds (7 stages on `2.41.10`, 8 on `2.42.6`, 5 on `2.43.1`, every one reachable through a program), and `programStages/VgsOuy9mXyZ`, the play object the entry names, answers 404 on the v41 seed. The entry is a property of the play database's content, and can only be re-verified where such a stage exists.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL on play `dev`, as database content. `programStages/VgsOuy9mXyZ` answers `{"name":"Nearby household investigation","id":"VgsOuy9mXyZ"}` with no `program`, and `/api/programStages` counts 29 stages against 28 reachable through programs. The local seed has no orphan stage (all 5 have a program, and `VgsOuy9mXyZ` is `404`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL on play `dev` rev `1de7caa`, which keeps the stage `VgsOuy9mXyZ` with `program: null` (29 stages, 28 reachable through a program); the local seed has no such stage (5 stages, all reachable).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL on play `stable-2-42-7` (rev `633b694`), as database content, read by GET only: `programStages/VgsOuy9mXyZ` answers `{"name":"Nearby household investigation","id":"VgsOuy9mXyZ"}` with no `program`, and 1 of the 33 stages `/api/programStages` lists has no program. Not run on the local stack, whose seed has no such stage.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL on play `stable-2-43-2` (rev `13927ae`), as database content, read by GET only: the same `VgsOuy9mXyZ` body with no `program`, and 1 of 44 stages without a program. Not run on the local stack.

**Repro:**

```bash
curl -su admin:district "https://play.im.dhis2.org/dev-2-43/api/programStages/VgsOuy9mXyZ.json?fields=id,name,program"
```

**Expected.** Every program stage belongs to a program - the API model requires `program` on
create, and the Maintenance app offers no way to make one without it.

**Actual.** `{"name":"Nearby household investigation","id":"VgsOuy9mXyZ"}` - no `program` field
at all. `/api/programStages` counts 29 stages while only 28 are reachable through any program, so
any consumer that joins stages through programs silently disagrees with the flat count.

**Workaround applied in the dhis2w-fhir pack:** none needed - the generator walks stages through their
programs ([`packages/dhis2w-fhir/src/dhis2w_fhir/resources/questionnaires/`](https://github.com/winterop-com/dhis2w-fhir/tree/main/packages/dhis2w-fhir/src/dhis2w_fhir/resources/questionnaires/)), so the orphan is
never published. Recorded because a stage count read off `/api/programStages` will not match what
the guide serves, and that is the instance's inconsistency, not the projection's.

---

### 111. Metadata `name` fields store comparison characters literally and serve them unescaped

A metadata `name` can carry `<` and `>` as characters, and the API serves them
as characters — `"Fixed, <1y"`, `"<5"` — with no escaping anywhere on the wire.
That is the correct behaviour for a data field, and it is worth recording
because a consumer that pipes a `name` into markup without escaping produces
broken markup, and because the pre-escaped spelling this entry was originally
filed on (`"Fixed, &lt;1y"`) exists on no instance in reach today.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks; and the six play channels. Originally filed
against `play.im.dhis2.org/dev-2-43` in 2026-06.

**Status (2026-09-07):** no pre-escaped entity on any of the six play channels or on the local `2.43.1.0` seed: `filter=name:like:%26lt%3B` answers `total: 0` everywhere, while the literal `<` form finds the seven names that contain it (`"Fixed, <1y"` reads back unescaped). The entry's own repro line lacked the `&` and answered 0 for that reason.

**Status (2026-09-11):** INVERTED on all three, which is why the entry above describes the unescaped storage rather than the pre-escaped entities it was filed on. `filter=name:like:%26lt%3B` answers `total: 0` on `categoryOptionCombos`, `categoryOptions`, `options`, `dataElements` and `indicators` on `2.41.10`, `2.42.6` and `2.43.1` alike, while `filter=name:like:%3C` finds the names that carry the character (`{"name":"<5","id":"TV20yJkWEsg"}` on the v41 seed, `"Fixed, <1y"` on all three). Whatever database held escaped names when this was filed, it was a property of that database's content; no pinned release produces them.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** INVERTED, as on v41 to v43. `filter=name:like:%3C` finds the literal names (`"Fixed, <1y"`, `"<5"`, `"Vitamin A given to < 5y"`), and `filter=name:like:%26lt%3B` answers `total: 0` on `categoryOptionCombos`, `categoryOptions`, `options`, `dataElements` and `indicators`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** INVERTED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** INVERTED, unchanged. `filter=name:like:<` finds the literal names (`"Fixed, <1y"`, `"<1y"`, `"<5"`, `"Vitamin A given to < 5y"`), and `filter=name:like:&lt;` answers `total: 0` on `categoryOptionCombos`, `categoryOptions`, `options`, `dataElements` and `indicators`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** INVERTED, as on 2.43.1 and 2.44. `filter=name:like:&lt;` answers `total: 0` on `categoryOptionCombos`, `categoryOptions`, `options`, `dataElements` and `indicators`, while `filter=name:like:<` finds the literal names (`"Fixed, <1y"`, `"Outreach, <1y"`, `"<1y"`, `"<5"`, `"Vitamin A given to < 5y"`; `indicators` holds none). Play 2.43.2 matches: entity form 0, literal form 7 category option combos and 28 data elements.

**Repro:**

```bash
U=http://localhost:8080
# The literal character is what is stored:
curl -su admin:district -G "$U/api/categoryOptionCombos" \
  --data-urlencode 'filter=name:like:<' --data-urlencode 'fields=id,name' --data-urlencode 'pageSize=3'
# -> {"categoryOptionCombos":[{"name":"Fixed, <1y","id":"Prlt0C1RF0s"}, ...]}

# The entity spelling matches nothing, on any resource type:
curl -su admin:district -G "$U/api/categoryOptionCombos" --data-urlencode 'filter=name:like:&lt;'
# -> {"pager":{"total":0}, ...}
```

`categoryOptions`, `options`, `dataElements` and `indicators` answer the same way on every major.

**Expected:** a `name` carries the name as text and any escaping is the consumer's business at
render time — which is what happens.

**Actual:** the same, on every reachable instance. No pre-escaped entity was found in any `name`
on any of the three seeds or the six play channels.

**Impact:** a consumer that renders a `name` into HTML, or into a FHIR narrative, must escape it
itself; the API will not have done it. A consumer that assumes the opposite — that names arrive
pre-escaped — double-escapes.

**Workaround in the dhis2w-fhir pack:**
[`packages/dhis2w-fhir/src/dhis2w_fhir/validation/substitution.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/validation/substitution.py) matches both spellings of each
comparison, the character and the entity, so the substitute posture rewrites
`"Mortality &lt; 5 years"` and `"Mortality < 5 years"` to the same published wording, with the
stored spelling kept recoverable as the `dhis2-name` property. The entity half of that match is a
guard against a database that holds the escaped spelling, not against anything a current release
produces.

**How to know it's resolved:** nothing to fix upstream. The entry stays as the record that names
arrive unescaped, so a consumer knows where the escaping belongs.

---

## Translations

**Summary.** The translations sub-resource refuses `POST` with an error about removing collection members, and returns translations in a content-derived order that discards the order they were written in. A client that writes translations cannot use the method the rest of the API uses, and cannot read back what it wrote in a stable order.

**Versions affected:** 2.41.10 (2 of 2), 2.42.7 (2 of 2), 2.43.2 (2 of 2), 2.44-SNAPSHOT `c48aedc` (2 of 2). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#82](#82-post-apitypeuidtranslations-is-refused-with-e1004-only-identifiable-object-collections-can-be-removed-from), [#83](#83-an-objects-translations-come-back-in-a-content-derived-order-that-discards-the-order-they-were-written-in).

### 82. `POST /api/<type>/{uid}/translations` is refused with `E1004` "Only identifiable object collections can be removed from"

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`). Login as `admin/district`.

**Status per major (local stacks, 2026-09-07):** STILL on all three: `PUT .../translations` answers 204; `POST` on the same path answers `409 E1004` with the "removed from" wording.

**Status (2026-09-11):** STILL on all three: `204` on `PUT`, `409 E1004` on `POST`, `405` on `PATCH`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `PUT .../translations` answers 204, `POST` with the same body answers `409 E1004 "Only identifiable object collections can be removed from."`, and `PATCH` answers 405.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. On an own data element, `PUT .../translations` answers 204, `POST` with the same body answers `409 E1004 "Only identifiable object collections can be removed from."`, and `PATCH` answers 405.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1. On an own data element, `PUT .../translations` answers 204, `POST` with the same body answers `409 E1004 "Only identifiable object collections can be removed from."`, and `PATCH` answers 405.

**Repro:**

```bash
# PUT writes the whole translation list and answers 204 No Content.
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  -X PUT 'http://localhost:8080/api/dataElements/s46m5MS0hxu/translations' \
  -H 'Content-Type: application/json' \
  -d '{"translations":[{"property":"NAME","locale":"lo","value":"BCG"}]}'
# 204

# POST with the same body and the same path is refused.
curl -s -u admin:district \
  -X POST 'http://localhost:8080/api/dataElements/s46m5MS0hxu/translations' \
  -H 'Content-Type: application/json' \
  -d '{"translations":[{"property":"NAME","locale":"lo","value":"BCG"}]}'
# {"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR",
#  "message":"Only identifiable object collections can be removed from.","errorCode":"E1004"}
```

**Expected:** either `POST` adds to the translation list - the verb's usual meaning on a
sub-collection - or it is refused as an unsupported method on this path.

**Actual:** `409 E1004` with a message about **removal**, answering a request that adds.
The sub-collection router treats `/translations` as an identifiable-object collection and
reports the failure in the vocabulary of the `DELETE` handler, so the message names the
wrong operation and the wrong reason. `PATCH` on the same path answers `405 Method Not
Allowed`, which is the honest shape the `POST` answer should have had.

**Impact:** a caller reading the message looks for what it is trying to remove, and there
is nothing. The path is discoverable and the verb is the obvious one to reach for, so this
costs a round of debugging on first contact with the endpoint.

**Workaround in this repo:** `infra/scripts/seed/fhir_variations.py` writes translations
with `PUT` and records the refusal beside the call. Whole-list replacement is what makes
the seed idempotent, so `PUT` is the right verb here regardless.

**Verifier:** none yet.

---

### 83. An object's `translations` come back in a content-derived order that discards the order they were written in

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`) and play
`2.43.2`. Login as `admin/district` locally.

**Status per major (local stacks, 2026-09-07):** STILL on all three: translations written as `lo, fr, ar` read back as `ar, lo, fr` on every read (ten to thirty consecutive reads, byte-identical), and a re-`PUT` in reversed order reads back the same way. The order is content-derived and stable, not the write order.

**Status (2026-09-11):** STILL on all three: the read-back order is content-derived and survives a reversed re-`PUT`; on `2.41.10` `lo, fr, ar` reads back `ar, lo, fr` on 15 consecutive reads.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The read-back order is content-derived: `fr,ar,lo` and `ar,lo,fr` both read back `lo,fr,ar` (15 identical reads), changing only the `lo` value reshuffles it to `fr,lo,ar`, and `de,es,it` reads back `de,it,es`. On this build the entry's own `lo,fr,ar` input happens to match the derived order, so a single-order retest looks like a fix but is not one.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. With the same three values, the inputs `lo,fr,ar`, `ar,fr,lo` and `fr,ar,lo` all read back `lo,fr,ar` (15 identical reads each), and `de,es,it` reads back `de,it,es`. Changing only the `lo` value reshuffles the order (`fr,ar,lo` for one value, `fr,lo,ar` for another).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. With values A/B/C, the inputs `lo,fr,ar`, `ar,fr,lo` and `fr,ar,lo` all read back `ar,lo,fr` (15 identical reads each), `de,es,it` reads back `it,es,de`, and changing only the `lo` value reshuffles it to `ar,fr,lo`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. With values A/B/C, the inputs `lo,fr,ar`, `ar,fr,lo` and `fr,ar,lo` all read back `ar,lo,fr` (15 identical reads each), `de,es,it` reads back `it,es,de`, and changing only the `lo` value to `ZZZ` reshuffles it to `ar,fr,lo` (another value, `Q`, keeps `ar,lo,fr`).

**Repro:**

```bash
# Write three translations in a stated order: lo, fr, ar.
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  -X PUT 'http://localhost:8080/api/dataElements/eaqTAe51jnW/translations' \
  -H 'Content-Type: application/json' \
  -d '{"translations":[{"property":"NAME","locale":"lo","value":"A"},
                       {"property":"NAME","locale":"fr","value":"B"},
                       {"property":"NAME","locale":"ar","value":"C"}]}'

# Read it back; the order is ar, lo, fr — and stays that way on every read.
for i in $(seq 1 30); do
  curl -s -u admin:district "http://localhost:8080/api/dataElements/eaqTAe51jnW?fields=translations&_=$i" \
  | python3 -c "import sys,json;print(''.join(t['locale'] for t in json.load(sys.stdin)['translations']),end=' ')"
done; echo

# Re-PUT the identical body: same ar, lo, fr. PUT the three entries in reversed
# input order (ar, fr, lo): still ar, lo, fr.
```

**Expected:** the read-back preserves the order the caller wrote, or DHIS2 documents the
order it imposes so a generator can reproduce it without re-sorting.

**Actual:** `Translation` is held in a Java `Set`, so the serialised order is derived from
the entries' content, not from the write. Thirty reads of the local object and eight of the
play object return byte-identical orders, so the order is deterministic per read — but
`lo, fr, ar` goes in and `ar, lo, fr` comes out, and reversing the input order changes
nothing. The caller's ordering is discarded with no signal. The same holds for every
translated class tried: `dataElements`, `dataSets`, `programs`, `programStages`,
`trackedEntityAttributes`, `optionSets`, `organisationUnits`.

**Impact:** anything that writes DHIS2 translations into a generated file cannot round-trip
an author-chosen order, and the hash order shifts whenever a translation VALUE changes — so
an edit to one string reshuffles the file around it. A generator has to impose an order of
its own or accept churn unrelated to the change being made.

**Workaround in the dhis2w-fhir pack:** [`packages/dhis2w-fhir/src/dhis2w_fhir/i18n.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/i18n.py) sorts every
selected translation list by the normalised locale tag and deduplicates on it, so the
generated file carries an order this repo chose rather than the one DHIS2 derived, and an
unrelated value edit does not reshuffle it.

**How to know it's fixed:** the read-back above returns `lo, fr, ar` — the order written.

**Verifier:** none yet.

---

## Sharing

**Summary.** External access is withdrawn from the sharing model but still accepted on writes: `externalAccess` answers 200 and is discarded, `GET /api/sharing` reports no `meta.allowExternalAccess`, and there is no reliable server-side filter for objects with non-default sharing. A sharing audit cannot ask the server which objects are shared beyond the default, and a write that looks successful may have changed nothing.

**Versions affected:** 2.41.10 (3 of 3), 2.42.7 (3 of 3), 2.43.2 (3 of 3), 2.44-SNAPSHOT `c48aedc` (3 of 3). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#38](#38-sharingobjectexternalaccess-dropped-from-the-wire-schema-writes-that-carry-it-answer-200-and-discard-it), [#59](#59-no-reliable-server-side-filter-for-non-default-sharing-publicaccessexternalaccess-are-unfilterable-sharingpublic-is-an-ineffective-volume-reducer), [#101](#101-get-apisharing-reports-no-metaallowexternalaccess-so-no-caller-can-discover-whether-a-type-permits-external-access-at-all).

### 38. `SharingObject.externalAccess` dropped from the wire schema; writes that carry it answer 200 and discard it

**Observed on:** the field's presence tracks the RELEASE-versus-DEV channel, not the major. Absent on local `2.43.1` (`dhis2/core`, `make dhis2-run`) and on play `2.41.10` / `2.42.7` / `2.43.2`. Present on the released `2.42.4.1` image this repo pins, where a write to it is honoured.

**Status (2026-09-07):** the field symptom is unchanged on all six play channels and on the local `2.42.6.0` / `2.43.1.0` stacks (`fields=id,externalAccess,sharing` returns no `externalAccess`). The schema half no longer discriminates by channel: the released `2.42.6.0` and `2.41.9.1` generated trees drop `Sharing.external` and `Access.externalize` too, and on `2.41.9.1` the OpenAPI document at `?path=/api/sharing` names no sharing component at all. The v41 and v42 `SharingBuilder` still accept `external_access`; aligning them with v43 is a follow-up now that no pinned release declares the field.

**Status (2026-09-11):** STILL on all three, and the withdrawal is now complete: `2.41.10` and `2.42.6` also accept `externalAccess:true` at `200 "Access control set"` and discard it, and neither live document declares `SharingObject.externalAccess` or `Sharing.external` any more. The Index lists the entry with the cross-major ones for that reason. The 2026-09-07 follow-up is discharged in this branch: `dhis2w_client.v41.sharing` and `dhis2w_client.v42.sharing` no longer build the field, matching `dhis2w_client.v43.sharing`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The document's `SharingObject` properties are `displayName,id,name,publicAccess,user,userAccesses,userGroupAccesses` and `Sharing` is `owner,public,userGroups,users`; `PUT /api/sharing?type=visualization&id=...` with `externalAccess:true` answers `200 "Access control set"` and the read-back carries no `externalAccess` (`meta` shows only `allowPublicAccess`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The document's `SharingObject` is `displayName,id,name,publicAccess,user,userAccesses,userGroupAccesses` and `Sharing` is `owner,public,userGroups,users`; `PUT /api/sharing` with `externalAccess:true` answers `200 "Access control set"` on a data element and on a visualization, and neither read-back carries `externalAccess`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The document's `SharingObject` is `displayName,id,name,publicAccess,user,userAccesses,userGroupAccesses` and `Sharing` is `owner,public,userGroups,users`; `PUT /api/sharing` with `externalAccess:true` answers `200 "Access control set"` on a data element and on a visualization, and neither read-back carries `externalAccess`.

**Repro (schema half, per channel):**

```bash
# `sharingObject` is not an /api/schemas type on ANY version — the OpenAPI component is the
# only introspection surface that describes it:
curl -s -u admin:district -g 'http://localhost:8080/api/schemas/sharingObject?fields=properties[fieldName]'
# -> 404 E1005 "Type sharingObject does not exist."

curl -s -m 90 -u admin:district 'http://localhost:8080/api/openapi/openapi.json?path=/api/sharing' \
  | python3 -c "import sys,json;print(sorted(json.load(sys.stdin)['components']['schemas']['SharingObject']['properties']))"
# 2.41.10 / 2.42.7 / 2.43.2 / local 2.43.1:
#   ['displayName','id','name','publicAccess','user','userAccesses','userGroupAccesses']
# released 2.42.4.1:
#   ['displayName','externalAccess','id','name','publicAccess','user','userAccesses','userGroupAccesses']
```

**Repro (write half):**

```bash
curl -s -u admin:district -X PUT 'http://localhost:8080/api/sharing?type=dataElement&id=<UID>' \
  -H 'Content-Type: application/json' \
  -d '{"object":{"publicAccess":"r-------","externalAccess":true,"userAccesses":[],"userGroupAccesses":[]}}'
# -> 200 {"httpStatus":"OK","httpStatusCode":200,"message":"Access control set"}
curl -s -u admin:district 'http://localhost:8080/api/sharing?type=dataElement&id=<UID>'
# -> the read-back object carries no `externalAccess` key at all
```

**Expected:** an instance whose `SharingObject` no longer declares `externalAccess` refuses a write that carries it, or keeps declaring the field. A `200 "Access control set"` for a payload whose central instruction was discarded is the worst outcome — the caller believes the setting took effect.

**Actual:** the field is gone from `SharingObject` on every dev channel, v41 and v42 included, and the write is accepted and silently dropped. `GET /api/dataElements/<id>?fields=id,externalAccess,sharing` also omits it, returning only `{"sharing":{"owner":...,"users":{},"userGroups":{},"public":"r-------"},"id":...}`. Sharing changes on those instances honour `publicAccess` + `userAccesses` + `userGroupAccesses` and nothing else.

Beware a second, separate mechanism that reads identically: on a released 2.42.4.1 the field IS honoured on a type that permits external access (a `visualization` reads back `"externalAccess": true`), but a `dataElement`, whose `meta.allowExternalAccess` is `false`, answers the same 200 and stays `externalAccess: false`. That is the per-type external-access gate, not the schema drop.

**Impact:** any caller carrying an `externalAccess` setting in sharing payloads. The per-major split is not the axis: a released 2.42 patch beyond 2.42.4.1 will carry the same drop the dev snapshot already shows, so `dhis2w_client.v42.sharing` keeping `external_access` will start writing a field that instance's schema no longer declares.

**Workaround in this repo:** `dhis2w_client.v43.sharing.SharingBuilder` does not expose `external_access`, and `to_sharing_object()` does not emit `externalAccess` in the materialised wire shape. The v42 sibling (`dhis2w_client.v42.sharing`) carries the field, matching the pinned `2.42.4.1` image. The per-version dispatch at `Dhis2Client.connect()` picks the right builder per detected server version. See `packages/dhis2w-client/src/dhis2w_client/v43/sharing.py`.

**How to know it's fixed:** the OpenAPI `SharingObject` component lists `externalAccess` again, or a write carrying the undeclared field is refused instead of accepted. When the v42 pin moves to a released 2.42.5+ that has dropped it, the v42 builder drops `external_access` too.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_38_v43_live_sharing_schema_lacks_external_access`

---

### 59. No reliable server-side filter for non-default sharing: `publicAccess`/`externalAccess` are unfilterable, `sharing.public` is an ineffective volume reducer

**Observed on:** DHIS2 `2.42.5.1` (play server `https://play.im.dhis2.org/stable-2-42-5-1`), 2026-06-20.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three for the unfilterable half (`E1003` on `externalAccess` and on `publicAccess`). The volume-reducer half does not hold on these seeds: `sharing.public` narrows 77 data elements to 10 on `2.41.10`, 78 to 11 on `2.42.6` and 75 to 8 on `2.43.1`, because the seed's default object sharing is private, unlike the public-readable demo database the entry was filed against. The filter is an effective reducer exactly where default sharing is not public.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `filter=externalAccess:eq:true` and `filter=publicAccess:!eq:--------` both answer `400 E1003 "Unknown path property: ..."`. `sharing.public:!eq:--------` narrows 74 data elements to 7 on the local seed, where default sharing is private, but only 1503 to 1499 on play `dev`, whose defaults are public-readable.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. `filter=externalAccess:eq:true` and `filter=publicAccess:!eq:--------` both answer `400 E1003 "Unknown path property: ..."`. `sharing.public:!eq:--------` narrows 73 data elements to 6 on the local seed, where default sharing is private, and only 1037 to 1033 on play `dev` rev `1de7caa`, whose defaults are public-readable.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `filter=externalAccess:eq:true` and `filter=publicAccess:!eq:--------` both answer `400 E1003 "Unknown path property: ..."` locally and on play. `sharing.public:!eq:--------` narrows 86 data elements to 19 on the local seed, where default sharing is private, and only 1044 to 1040 on play `stable-2-42-7`, whose defaults are public-readable.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `filter=externalAccess:eq:true` and `filter=publicAccess:!eq:--------` both answer `400 E1003 "Unknown path property: ..."` locally and on play. `sharing.public:!eq:--------` narrows 80 data elements to 13 on the local seed, where default sharing is private, and only 1133 to 1129 on play `stable-2-43-2`, whose defaults are public-readable.

**Repro (against any v42 instance):**

```bash
BASE=https://play.im.dhis2.org/stable-2-42-5-1

# The legacy top-level sharing fields are not filterable (and field selection no longer returns them):
curl -sg -u admin:district "$BASE/api/dataSets?filter=externalAccess:eq:true&fields=id&pageSize=1"
# {"httpStatus":"Bad Request","httpStatusCode":400,"status":"ERROR",
#  "message":"Unknown path property: externalAccess","errorCode":"E1003"}
curl -sg -u admin:district "$BASE/api/dataSets?filter=publicAccess:!eq:--------&fields=id&pageSize=1"
# 400 E1003 "Unknown path property: publicAccess"

# The nested sharing.public filter IS honored, but it only narrows volume when the instance's
# default object sharing is private. On a demo DB whose metadata defaults are public-readable,
# it returns ~everything, so it cannot bound a sharing scan:
curl -sg -u admin:district "$BASE/api/dataElements?fields=id&pageSize=1"                                     # pager.total = 1037
curl -sg -u admin:district "$BASE/api/dataElements?filter=sharing.public:!eq:--------&fields=id&pageSize=1"  # 1033
curl -sg -u admin:district "$BASE/api/dataElements?filter=sharing.public:eq:--------&fields=id&pageSize=1"   # 4
```

**Expected:** a filterable predicate for "this object has non-default sharing" (custom public access, external access, or any explicit user/group share) so a security scan can fetch only the security-relevant slice.

**Actual:** the legacy `publicAccess` / `externalAccess` properties are rejected with `E1003`; the nested `sharing.public` filter works but (a) catches only the public axis, so objects with default public access plus an explicit user/group share are missed, and (b) is useless as a volume reducer on instances whose default object sharing is public-readable.

**Workaround in this repo:** the security `sharing` check pages each focus type and decodes the sharing block client-side rather than relying on a server-side filter, bounded by `--max-objects` with a loud truncation note. See `_run_sharing` / `_scan_focus_type` in [`dhis2w_security/v43/audit.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/v43/audit.py) and the non-default-sharing predicate `FetchedObject.has_non_default_sharing` in [`dhis2w_security/core/sharing/builder.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/sharing/builder.py).

**Verifier:** none yet.

---

### 101. `GET /api/sharing` reports no `meta.allowExternalAccess`, so no caller can discover whether a type permits external access at all

The `meta` block on `GET /api/sharing` exists to tell a caller which parts of a sharing payload
this type will honour. The Web API documentation shows it carrying both `allowPublicAccess` and
`allowExternalAccess`. On `2.43.1` it carries only `allowPublicAccess`, and the instance's own
`SharingMeta` component declares only that one property. Since `SharingObject.externalAccess` is
gone from the same document (#38) and a write carrying `externalAccess` is accepted and
discarded, the meta block was the one surface that could have warned a caller in advance — and
it is now silent rather than saying `false`.

**Observed on:** DHIS2 `2.43.1`, revision `9cbfbf3` (local `dhis2/core` stack, `admin:district`).
Documented shape from
`https://docs.dhis2.org/en/develop/using-the-api/dhis-core-version-master/sharing.html`, whose
example response body carries `"allowPublicAccess": true` alongside `"allowExternalAccess": false`.

**Status (2026-09-07):** STILL on `2.43.1.0` (local) and on all six play channels: `GET /api/sharing` carries only `meta.allowPublicAccess`.

**Status (2026-09-11):** STILL on all three: `"meta":{"allowPublicAccess":true}` and nothing else. Stronger on `2.41.10`, which carries **no `SharingMeta` component at all**, so neither the document nor the wire mentions `allowExternalAccess`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `GET /api/sharing?type=dataSet` and `type=program` answer `"meta":{"allowPublicAccess":true}` and nothing else, locally and on play. `SharingMeta` declares only `allowPublicAccess`, and `SharingObject` has no `externalAccess`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `GET /api/sharing?type=dataSet` and `type=program` answer `"meta":{"allowPublicAccess":true}` and nothing else, locally and on play; `SharingMeta` declares only `allowPublicAccess` and `SharingObject` has no `externalAccess`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `GET /api/sharing?type=dataSet` and `type=program` answer `"meta":{"allowPublicAccess":true}` and nothing else, locally and on play `stable-2-43-2`; both documents' `SharingMeta` declare only `allowPublicAccess` and `SharingObject` has no `externalAccess`.

**Repro** (read-only):

```bash
# The live meta block, on a type that has sharing.
curl -s -u admin:district 'http://localhost:8080/api/sharing?type=dataSet&id=BfMAe6Itzgt'
# -> {"meta":{"allowPublicAccess":true},
#     "object":{"id":"BfMAe6Itzgt","name":"Child Health","displayName":"Child Health",
#      "publicAccess":"--------","user":{"id":"M5zQapPyTZI","name":"admin admin"},
#      "userGroupAccesses":[],"userAccesses":[]}}
# `program` answers the same one-key meta block.

# The instance's own component declaration agrees: one property, not two.
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json' \
  | python3 -c "import sys,json;c=json.load(sys.stdin)['components']['schemas'];print(sorted(c['SharingMeta']['properties']),sorted(c['SharingObject']['properties']))"
# -> ['allowPublicAccess'] ['displayName', 'id', 'name', 'publicAccess', 'user', 'userAccesses', 'userGroupAccesses']
```

**Expected:** the meta block enumerates every sharing capability the type has, reporting `false`
for the ones it lacks, so a caller can decide what to send before sending it. That is what the
documentation shows and what the block is for.

**Actual:** `allowExternalAccess` is absent from the response and from `SharingMeta`. A caller
cannot distinguish "this type forbids external access" from "this instance has no concept of
external access", because the wire says the same nothing in both cases.

**Impact:** compounding on #38. There, a sharing write carrying `externalAccess` answers `200`
and drops the field. A caller that wanted to check first has nowhere to look: the meta block is
the documented place, and the key is gone. On a mixed estate — this repo's v42 pin still
declares `SharingObject.externalAccess` — a client cannot probe an instance to learn which shape
it is talking to, so the branch has to be made on the detected server version instead of on
anything the instance says about itself.

**Workaround in this repo:** the sharing helpers branch on the detected major rather than on
`meta`: `dhis2w_client.v43.sharing` neither sends nor reads `externalAccess`, while
`dhis2w_client.v42.sharing` carries it for the pinned `2.42.4.1` image, with
`Dhis2Client.connect()` choosing between them. `docs/api/sharing.md` describes the fields the
helpers expose.

**How to know it's fixed:** `meta` carries `allowExternalAccess` again — with either value —
and the `SharingMeta` component declares it.

**Verifier:** none yet.

---

## Maps

**Summary.** A map layer cannot be written with its references through the API. The metadata importer fails with a transient-object Hibernate error on a layer's organisation units, data elements or fixed periods, and the direct `/api/maps` route accepts the map while discarding the references. A map built by a client loses its content on save.

**Versions affected:** 2.41.10 (1 of 3), 2.42.7 (2 of 3), 2.43.2 (3 of 3), 2.44-SNAPSHOT `c48aedc` (2 of 3). Not retested or inconclusive: 2 on 2.41.10, 1 on 2.42.7, 1 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#114](#114-v41-24191-a-map-layer-cannot-be-saved-with-its-references-through-the-api), [#138](#138-a-map-layers-fixed-periods-cannot-be-written-through-apimetadata-periods-fails-on-a-transient-period-and-rawperiods-is-dropped), [#165](#165-importing-a-map-layer-with-the-axes-a-read-gives-clears-its-data-items-and-organisation-units).

### 114. v41 `2.41.9.1`: a map layer cannot be saved with its references through the API

A `Map` carries its layers inline as `mapViews[]`. On `2.41.9.1` the metadata
importer refuses any layer that names an organisation unit or a data element,
and the direct `/api/maps` route accepts the map while discarding every
reference inside the layer. There is no third path: `POST /api/mapViews` is
`405`. The release also lists no `mapView` schema, which is what the importer's
preheat walks to resolve nested references, so the two facts are one change;
`2.41.10` lists the schema again and the importer path works again with it.

**Observed on:** `dhis2/core:2.41.9.1` (rev `7a50918`, build `2026-08-10T14:20:53Z`), local stack, admin/district, Sierra Leone seed. `GET /api/schemas/mapView.json` is `404` there. `play.im.dhis2.org/dev-2-41` (`2.41.11-SNAPSHOT`) lists `mapView` again; its write path was not exercised (play is read-only for this repo).

**Status (2026-09-11):** the metadata path is fixed on `2.41.10` and the rest of the entry stands. Repro step 1 answers `HTTP 200 {"status":"OK","stats":{"created":1,...}}` and the layer reads back `{"organisationUnits":[{"id":"ImspTQPwCqd"}],"organisationUnitLevels":[2],"layer":"boundary"}`, and a thematic layer keeps `dataDimensionItems[].dataElement` with no `TransientPropertyValueException` — the entry's own fix criterion. Maps are authored through `/api/metadata` on every major now: `dhis2w_client.v41.maps` no longer refuses before the wire, `infra/scripts/seed/maps.py` seeds layered maps on v41, and `infra/scripts/verify_examples.py` no longer skips the two map examples there. Steps 2 and 3 are unchanged on `2.41.10`: `POST /api/maps` answers `201` and `PUT` `200`, both reading the layer back with `organisationUnits: []` and `organisationUnitLevels: []`, and `POST /api/mapViews` answers `405`. `POST /api/maps` discards the references on `2.42.6` and `2.43.1` too, so that half of the entry is cross-major. One mechanism the entry does not name: on `2.41.10` a layer carrying explicit `columns` / `rows` / `filters` dimension descriptors imports `200` and reads back with `organisationUnits: []` and `organisationUnitLevels: []`, while the identical payload without them keeps both — the empty `ou` / `dx` descriptors overwrite the sibling collections, and the `layer` value is not the discriminator.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** PARTIAL. The metadata path works: step 1 answers `200 created:1`, the boundary layer reads back `{"organisationUnits":[{"id":"ImspTQPwCqd"}],"organisationUnitLevels":[2]}`, a thematic layer keeps `dataDimensionItems[].dataElement`, and `/api/schemas/mapView` is `200`. Steps 2 and 3 are unchanged: `POST /api/maps` answers `201` and the layer reads back `organisationUnits: []`, `organisationUnitLevels: []`, and `POST /api/mapViews` answers `405`. A layer's fixed periods fail on their own through `/api/metadata` on 2.44 (#138).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, as on 2.42.6: the v41-only importer failure does not apply. Step 1 answers `200 created:1` and the boundary layer reads back `organisationUnits:[{"id":"ImspTQPwCqd"}]`, `organisationUnitLevels:[2]`, and a thematic layer keeps `dataDimensionItems[].dataElement`; steps 2 and 3 hold: `POST /api/maps` (201) and `PUT` (200) read the layer back with `organisationUnits: []`, `organisationUnitLevels: []`, and `POST /api/mapViews` answers 405.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL, as on 2.43.1: the v41-only importer failure does not apply. Step 1 answers `200 created:1` and the boundary layer reads back `organisationUnits:[{"id":"ImspTQPwCqd"}]`, `organisationUnitLevels:[2]`, and a thematic layer keeps `dataDimensionItems[].dataElement`; steps 2 and 3 hold: `POST /api/maps` (201) and `PUT` (200) read the layer back with `organisationUnits: []`, `organisationUnitLevels: []`, and `POST /api/mapViews` answers 405. The fresh-install failure of map layers with fixed periods on this release belongs to #138.

**Repro:**

```bash
U=http://localhost:8080; H='Content-Type: application/json'

# 1. A boundary layer naming one organisation unit, through the metadata importer.
curl -g -s -u admin:district -H "$H" -w ' HTTP %{http_code}\n' \
  "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=ALL" \
  -d '{"maps":[{"id":"W4cMapProb1","name":"probe","longitude":-11.8,"latitude":8.5,"zoom":7,"basemap":"openStreetMap",
       "mapViews":[{"layer":"boundary","opacity":1,"organisationUnits":[{"id":"ImspTQPwCqd"}],"organisationUnitLevels":[2],"organisationUnitSelectionMode":"SELECTED"}]}]}'
# -> HTTP 409 {"message":"org.hibernate.TransientObjectException: object references an unsaved transient instance
#     - save the transient instance before flushing: org.hisp.dhis.organisationunit.OrganisationUnit"}
# A thematic layer fails the same way on its data element:
#     "org.hibernate.TransientPropertyValueException: ... org.hisp.dhis.common.DataDimensionItem.dataElement -> org.hisp.dhis.dataelement.DataElement"
# `preheatMode=ALL` changes nothing. A map with no `mapViews`, or a layer with no references, imports with 200.

# 2. The same map through the direct route.
curl -g -s -u admin:district -H "$H" -w ' HTTP %{http_code}\n' "$U/api/maps" \
  -d '{"id":"W4cMapProb4","name":"probe","longitude":-11.8,"latitude":8.5,"zoom":7,"basemap":"openStreetMap",
       "mapViews":[{"layer":"boundary","opacity":1,"organisationUnits":[{"id":"ImspTQPwCqd"}],"organisationUnitLevels":[2],"organisationUnitSelectionMode":"SELECTED"}]}'
# -> HTTP 201
curl -g -s -u admin:district "$U/api/maps/W4cMapProb4?fields=mapViews[layer,organisationUnits,organisationUnitLevels]"
# -> {"mapViews":[{"organisationUnits":[],"organisationUnitLevels":[],"layer":"boundary"}]}
# A thematic layer loses `dataDimensionItems` and `organisationUnitLevels` the same way; `rawPeriods` survives.
# `PUT /api/maps/{uid}` behaves like the POST.

# 3. No standalone route for a layer.
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district -H "$H" -X POST "$U/api/mapViews" -d '{"layer":"boundary"}'
# -> 405
```

**Expected:** the importer resolves the nested layer's `organisationUnits[]` and `dataDimensionItems[].dataElement` the way it does on `2.41.8.x`, `2.42.6.0` and `2.43.1.0`, and answers 200 with the references kept.

**Actual:** the importer answers 409 with a Hibernate transient-instance error for any referenced object inside a layer; the direct route keeps the map and empties the layer's references, so the only maps `2.41.9.1` can author through the API are ones that render nothing.

**Impact:** every map-authoring path on v41: `MapsAccessor.create_from_spec` / `clone`, `d2w metadata maps create` / `clone`, the seed's dashboard maps, and `examples/client/map_create_choropleth.py` + `examples/cli/maps.sh`.

**Workaround in this repo:** every map-authoring path goes through `/api/metadata` on every major — `dhis2w_client.v{41,42,43}.maps.MapsAccessor.create_from_spec` and `clone` post the bundle rather than `POST /api/maps`, which discards a layer's references on all three. `infra/scripts/seed/maps.py` seeds layered dashboard maps on v41 through that path, and `infra/scripts/verify_examples.py` runs the two map-authoring examples on every major. A payload built by `MapLayerSpec` carries no explicit `columns` / `rows` / `filters`, which is what keeps the layer's references on `2.41.10`.

**Verifier:** none — the refusal the v41 accessor used to raise is gone with the metadata path, and `POST /api/maps` is not a route this repository takes on any major.

**How to know it's fixed:** `POST /api/maps` keeps the layer's `organisationUnits` and `dataDimensionItems` instead of emptying them, on every major; step 1 already answers `200` with the references intact from `2.41.10` on.

---

### 138. A map layer's fixed periods cannot be written through `/api/metadata`: `periods` fails on a transient `Period` and `rawPeriods` is dropped

**Observed on:** `2.43.1` rev `9cbfbf3` (local stack from the seeded v43 dump) and `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01. On `2.42.7` rev `633b694` (local stack, 2026-10-27) only the `rawPeriods` half holds: `periods` imports and is kept. The read side is the same on
all three: on play `stable-2-42-6`, `stable-2-43-1` and `dev`, 56 of 155 map views read back
`periods:[{"id":"2026"}]`, 47 carry `rawPeriods`, and `/api/schemas/mapView` lists `rawPeriods` as a
persisted, owned, writable collection.

**Status (2026-10-01):** new. Seen on 2.44 only so far; whether 2.43.1 and 2.42.6 keep `rawPeriods`
on the same import is unverified (restoring the same seed on a 2.43 stack settles it without a play
write).

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** NEW. A map layer with `periods:[{"id":"2024"}]` answers `409` `org.hibernate.TransientObjectException ... org.hisp.dhis.period.Period`, and the same layer with `rawPeriods:["2024"]` imports `200` and reads back `rawPeriods: []`, `periods: []`, while a visualization with the same `periods` keeps it. The seeded maps on the 2.43.1 stack also read back with no periods.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. A map layer with `periods:[{"id":"2024"}]` answers `409` `org.hibernate.TransientObjectException ... org.hisp.dhis.period.Period`, the same layer with `rawPeriods:["2024"]` imports 200 and reads back `rawPeriods: []`, `periods: []`, and a visualization with the same `periods` keeps `[{"id":"2024"}]`. All ten seeded map views on the restored seed read back with no periods.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, the first write test on v42. A map layer with `periods:[{"id":"2024"}]` imports `200` with no `TransientObjectException` and reads back `periods:[{"id":"2024"}]` (also for `1999` and `2031`, periods the seed does not hold), so the `periods` half does not reproduce on 2.42.7 and a client writing `periods` on v42 keeps the period. The same layer with `rawPeriods:["2024"]` imports 200 and reads back `rawPeriods: []`, `periods: []`, so the `rawPeriods` drop is cross-major. All nine seeded map views on this stack read back with no periods. Observed on now records the 2.42.7 result.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, and it now blocks fresh-install bulk imports. On a database with no `period` rows, which is every fresh install, a map view with fixed `periods` fails the whole `/api/metadata` transaction with `409 TransientObjectException ... org.hisp.dhis.period.Period`, under `atomicMode=OBJECT` and `NONE` alike, so one map layer stops a 1605-object bootstrap bundle (#23) and pass 1 of the #23 two-pass split. On the seeded database the same happens for `2019` and `202601`, periods with no row there. `importMode=VALIDATE` on the same payload answers `OK created 1`, so a validation pass approves a bundle the commit then refuses:

```bash
B='{"maps":[{"id":"W43GMap0002","name":"W43GMap0002 period probe","mapViews":[{"id":"W43GMvw0002","layer":"boundary","periods":[{"id":"2019"}],"organisationUnits":[{"id":"ImspTQPwCqd"}]}]}]}'
curl -gs -u admin:district -X POST -H 'Content-Type: application/json' "$U/api/metadata?importMode=VALIDATE" -d "$B"   # OK created 1
curl -gs -u admin:district -X POST -H 'Content-Type: application/json' "$U/api/metadata" -d "$B"                       # 409 TransientObjectException ... Period
```

This repository's seed loader escapes it only because it skips `maps` in the bundle and rebuilds them (`_SKIP_SECTIONS` in `infra/scripts/seed/loader.py`).

**Repro:**

```bash
U=http://localhost:8080; H='Content-Type: application/json'
curl -s -u admin:district -H "$H" "$U/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=ALL" \
  -d '{"maps":[{"id":"W44AMapPrb3","name":"probe","longitude":-11.8,"latitude":8.5,"zoom":7,"basemap":"openStreetMap","mapViews":[{"layer":"thematic1","thematicMapType":"CHOROPLETH","organisationUnits":[{"id":"ImspTQPwCqd"}],"organisationUnitLevels":[2],"dataDimensionItems":[{"dataDimensionItemType":"DATA_ELEMENT","dataElement":{"id":"DUSpd8Jq3M7"}}],"periods":[{"id":"2024"}]}]}]}'
# 409 "org.hibernate.TransientObjectException: object references an unsaved transient instance -
#      save the transient instance before flushing: org.hisp.dhis.period.Period"

# The same layer with "rawPeriods":["2024"] in place of "periods":
# 200; the layer reads back {"rawPeriods":[],"periods":[]}
```

**Expected:** the layer keeps its fixed period whichever way it is spelled, as a visualization with
the same `periods:[{"id":"2024"}]` does (it imports with 200 and keeps it).

**Actual:** one spelling is a Hibernate `409` and the other is dropped without a word. The seeded
maps on the local 2.44 stack (named for 2025) read back with `rawPeriods: []` and `periods: []`.

**Impact:** maps with fixed periods cannot be created or round-tripped through the API on 2.44, and
a seed or a backup restored through `/api/metadata` loses every layer's year. It is a sibling of
#114: the same `TransientObjectException` family on a map layer, with a period rather than
identifiable metadata as the reference.

**Workaround in this repo:** a layer described by its `columns` / `rows` / `filters` axes, period
included, keeps the period and its references when posted to `/api/maps` (checked on `2.41.10`, `2.42.7`,
`2.43.2` and `2.44-SNAPSHOT`, 2027-01-01). `maps.clone` in `dhis2w_client.v{41,42,43,44}.maps` sends a map
with a fixed period that way. `maps.create_from_spec` writes `rawPeriods` through the importer, which drops it.

**How to know it's fixed:** both spellings import with 200 and the layer reads back its period.

### 165. Importing a map layer with the axes a read gives clears its data items and organisation units

**Observed on:** `2.43.2` rev `13927ae` (local stack from the seeded v43 dump), 2027-01-01. Not tested on the other majors.

**Repro:**

```bash
U=http://localhost:8080; H='Content-Type: application/json'
# An owned read names each layer's axes, without their items:
curl -sg -u admin:district "$U/api/maps/mdsnjebmU2x?fields=:owner"
# mapViews[0]: "columns":[{"id":"dx"}], "rows":[{"id":"ou"}], "filters":[{"id":"pe"}],
#              "dataDimensionItems":[{...}], "organisationUnits":[{"id":"ImspTQPwCqd"}]

# Importing a layer that carries such an axis:
curl -s -u admin:district -H "$H" "$U/api/metadata" \
  -d '{"maps":[{"id":"ZzAxesProbe","name":"axes probe","mapViews":[{"layer":"thematic1","thematicMapType":"CHOROPLETH","columnDimensions":["dx"],"filterDimensions":["ou"],"organisationUnits":[{"id":"ImspTQPwCqd"}],"dataDimensionItems":[{"dataDimensionItemType":"DATA_ELEMENT","dataElement":{"id":"s46m5MS0hxu"}}],"columns":[{"id":"dx"}]}]}]}'
# 200 OK
curl -sg -u admin:district "$U/api/maps/ZzAxesProbe?fields=mapViews[organisationUnits,dataDimensionItems]"
# {"mapViews":[{"dataDimensionItems":[],"organisationUnits":[]}]}
```

**Expected:** what `fields=:owner` returns can be imported again, and the layer keeps the references it states.

**Actual:** the import answers 200 and the layer loses every data item and organisation unit. The same body
without `columns`, or with `"columns":[]`, keeps them.

**Impact:** a map exported with `:owner` and imported as a copy or a restore shows nothing.

**Workaround in this repo:** `maps.clone` in `dhis2w_client.v{41,42,43,44}.maps` leaves the three axes out of the
layers it imports.

**How to know it's fixed:** the import above reads back with its organisation unit and its data item.

---

## Aggregate data values and /api/dataValueSets import counts

**Summary.** The aggregate data value surface reports outcomes that do not match what it did. On 2.43 and 2.44 `importCount` never reports `imported`, `importStrategy=CREATE` overwrites a live value, a `DELETE` of a value never written creates a tombstone, and inline `"deleted": true` is counted as `updated`; on every major `atomicMode` has no effect, a push whose every row is ignored answers 409, a `DELETE`-strategy import is a soft delete that still blocks metadata deletion, `dryRun=true` writes on `/api/dataValues` and answers 500 for some data elements on `/api/dataValueSets`, and a value whose data set was deleted cannot be deleted. A client cannot reconcile what it sent with what was stored from the response alone.

**Versions affected:** 2.41.10 (6 of 15), 2.42.7 (7 of 15), 2.43.2 (14 of 15), 2.44-SNAPSHOT `c48aedc` (12 of 15). Not retested or inconclusive: 3 on 2.41.10, 3 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#2](#2-importstrategydelete-on-apidatavaluesets-is-a-soft-delete-that-still-blocks-parent-metadata-deletion), [#6](#6-bulk-apidatavaluesets-push-returns-409-even-when-every-rows-ignored-hiding-the-per-row-conflict-detail), [#50](#50-post--delete-apidatavalues-has-no-attributeoptioncombo-query-param--the-attribute-option-combo-is-addressed-by-cc--cp), [#84](#84-importstrategycreate-on-apidatavaluesets-overwrites-a-live-value-instead-of-conflicting), [#85](#85-apidatavaluesets-importcount-never-reports-imported-so-a-create-is-indistinguishable-from-a-correction), [#86](#86-blank-values-mean-opposite-things-on-the-two-data-surfaces-erasure-on-apitracker-e8120-on-apidatavaluesets), [#87](#87-importstrategydelete-of-a-data-value-that-was-never-written-materialises-a-tombstone-carrying-the-payloads-value), [#88](#88-inline-deleted-true-on-a-data-value-soft-deletes-it-but-is-counted-as-updated-never-deleted), [#112](#112-atomicmode-on-post-apidatavaluesets-has-no-effect-a-partly-invalid-import-commits-the-valid-rows-under-all-and-object-alike), [#129](#129-post-apidatavaluesetsdryruntrue-answers-500-dataentrygroupvalues-because-valid-is-null-for-five-of-one-data-sets-nineteen-data-elements), [#130](#130-post-apidatavaluesdryruntrue-accepts-dryrun-and-writes-the-value-anyway), [#140](#140-a-data-value-whose-data-set-has-been-deleted-cannot-be-deleted-through-the-api), [#161](#161-2427-answers-a-read-of-a-data-value-that-does-not-exist-with-409-and-no-error-code)., [#162](#162-an-identical-post-apidatavaluesets-counts-as-updated-and-rewrites-storedby-on-243-where-241-and-242-ignore-it), [#163](#163-writing-a-data-value-needs-sharing-on-the-data-element-on-241-and-242-and-not-on-243-or-244)

### 2. `importStrategy=DELETE` on `/api/dataValueSets` is a soft-delete that still blocks parent metadata deletion

**Observed on:** DHIS2 `2.42.4`.

**Status on v41 (`2.41.8.1`, local stack 2026-05-15):** test-setup divergence — `2.41.8.1` rejects the server-side `dataSetElements:!empty` filter with `400 E1003 "`!empty` is not a valid operator."`, so the v41 nightly was failing before the verifier reached the actual DELETE. v42/v43 still accept the filter. The verifier in this commit set fetches a small page and filters client-side instead so it runs identically on all three majors; whether the bug itself reproduces on v41 has not yet been observed (the verifier asserts the cross-version invariant on the next nightly run).

**Status per major (local stacks, 2026-09-07):** STILL on `2.41.9.1`, `2.42.6.0` and `2.43.1.0`, reproduced verbatim: the DELETE-strategy import answers 200 `deleted:1`, the row reads back with `deleted:true` and its value, and `DELETE /api/dataElements/{uid}` answers `409 E4030 "associated with another object: DataValue"`. Two refinements: the organisation unit the value sits on is blocked the same way (`DELETE /api/organisationUnits/{uid}` answers the same 409) while `DELETE /api/dataSets/{uid}` is unaffected; and on `2.42.6.0` the soft-delete leg is period-gated while the data set is still attached (`E7644` for a period outside the data set's open window), so the repro's period must sit inside the open window. The demonstration artefacts on the rebuilt stacks are `W4cDelDEv41` (v41), `W4cB2DE0001` / `W4cB2OU0001` (v42) and `W4cDelTest2` / `W4cDelOu001` (v43).

**Status (2026-09-11):** STILL on all three, verbatim: the DELETE-strategy import soft-deletes, the row reads back with its value, and the organisation unit the value sits on is blocked exactly as the data element is (`409 E4030 "associated with another object: DataValue"` for both).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The DELETE-strategy import answers 200 `deleted:1`, the row reads back with `deleted:true` and value 42, and both `DELETE /api/dataElements/{uid}` and `DELETE /api/organisationUnits/{uid}` answer `409 E4030 "associated with another object: DataValue"`, while the data set deletes with 200. Every batch of this sweep left objects behind for this reason (see the retest log).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A DELETE-strategy import of a value on `W42CDe00005` answers 200 `deleted:1`, the row reads back with `deleted:true` and value `42`, and `DELETE /api/dataElements/W42CDe00005` answers `409 E4030 "Object could not be deleted because it is associated with another object: DataValue"`. The organisation unit leg was not run (the only organisation units available are shared seed objects).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from the 2026-09-11 reading on 2.43.1. The DELETE-strategy import answers 200 `deleted:1`, the row reads back with `deleted:true` and value `42`, and both `DELETE /api/dataElements/W43CDe00001` and `DELETE /api/organisationUnits/W43COu00001` answer `409 E4030 "associated with another object: DataValue"`, while `DELETE /api/dataSets/W43CDs00001` answers 200.

**Repro:**

```bash
# Setup — create a DE, an OU (under a writable parent), a DS that links them.
# ... (see examples/client/bootstrap_zero_to_data.py for the full setup). Let:
DE=H0HdkBJ0EYy
OU=Q0WlKDIgZ34
DS=FvsZyFz8cbq

# Write a data value:
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"202603\",\"orgUnit\":\"$OU\",\"value\":\"42\"}]}"
# -> importCount {"imported": 1, ...}

# "Delete" the data value via importStrategy=DELETE:
curl -s -u admin:district -X POST \
  "http://localhost:8080/api/dataValueSets?importStrategy=DELETE" \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"202603\",\"orgUnit\":\"$OU\",\"value\":\"42\"}]}"
# -> importCount {"deleted": 1, ...}

# The row is still there — just flagged deleted=true:
curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataElement=$DE&orgUnit=$OU&period=202603&includeDeleted=true"
# -> {"dataValues":[{"dataElement":"...","period":"202603","orgUnit":"...","value":"42",
#                   "storedBy":"admin","deleted":true}]}

# Now try to delete the DE that the (soft-deleted) row references:
curl -s -u admin:district -X DELETE http://localhost:8080/api/dataElements/$DE
# -> 409 Conflict
# -> errorCode E4030
# -> "Object could not be deleted because it is associated with another object: DataValue"
```

**Expected:** After an explicit `importStrategy=DELETE`, referenced parent
metadata (DE, OU) should be deletable — either because (a) `DELETE` means
hard-delete when audits/changelogs are off, or (b) DHIS2 ignores
`deleted=true` rows when computing E4030 reference checks on metadata
deletion. The current behaviour is surprising to anyone who expects
`DELETE` semantics.

**Actual:** Data value persists forever at DB level (row is never removed,
only flagged). Parent metadata becomes permanently undeletable through the
API. The only recovery is direct SQL (`DELETE FROM datavalue WHERE
dataelementid = ...`) which bypasses DHIS2 entirely.

**Impact:**
- Every automated test harness that writes + tears down metadata leaks
  orphan DE/OU rows on the server, cluttering subsequent test runs unless
  the caller mints fresh UIDs every time.
- There is no API-driven way to fully tear down a dataset pipeline. Dev
  cycles (the whole point of a "zero-to-data" bootstrap example) require
  either DB access or a full stack reset.

**Workaround in this repo:** `examples/client/bootstrap_zero_to_data.py` executes the
soft-delete + DS delete, then documents that DE + OU are left behind, with
a pointer here. Rerunning the bootstrap mints fresh UIDs so no collision.

**Relevant DHIS2 source-side pointer:** error code `E4030` is raised by
`org.hisp.dhis.dbms.DbmsManager` (or similar); the reference-check almost
certainly uses a `SELECT 1 FROM datavalue WHERE ...` without a `deleted =
false` predicate. That missing predicate is probably a one-line fix.

**How to know it's fixed:** After the curl repro above, `DELETE
/api/dataElements/$DE` returns `200 OK` (or at least something other than
`E4030: associated with another object: DataValue`).

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_2_live_verifier`

---

### 6. Bulk `/api/dataValueSets` push returns 409 even when every row's `ignored`, hiding the per-row conflict detail

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status per major (local stacks, 2026-09-07):** STILL on all three. On `2.43.1.0` the response `status` is `ERROR` rather than `WARNING`, and the future-period lever the repro uses does not fire: a data set with `openFuturePeriods: 0` accepted `202712` and `209912` at 200 (dry run), so the 409 had to be provoked with a type violation (`value:"not-a-number"` on a NUMBER data element, conflict `E8122` with no `object`/`property`, #76). On `2.41.9.1` and `2.42.6.0` the far-period lever still answers `409 E7641`.

**Status (2026-09-11):** STILL on all three, and the far-future lever does fire on `2.43.1` after all: a data set with `openFuturePeriods: 0` refuses period `209912` with a `409`. It refuses as `E8023` with every `importCount` zero, not as the `E7641` with `ignored:1` that `2.42.6` and `2.41.10` still answer, which is why the 2026-09-07 run read the lever as dead — the 409 it saw came from the type violation `E8122`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A push whose only row is ignored answers `409` with `status: ERROR`, `importCount.ignored: 1`, `rejectedIndexes: [0]` and conflict `E8122` (non-numeric value on a NUMBER element). The far-future lever no longer fires for a superuser: period `209912` on a data set with `openFuturePeriods: 0` is accepted with 200 and stored, while a non-superuser is refused `409 E8030` for an out-of-window period (#139). On 2.44 that half of the repro has to run as a non-superuser.

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** the 2026-09-11 reading above does not hold. `E8023` is the attribute-option-combo check (#41), not the period window: a fresh write on `2.43.1` stores period `209912` for admin with 200 on a data set with `openFuturePeriods: 0`, and refuses it for a non-superuser with `409 E8030`, the same split as 2.44 (#139). The far-future half of this repro runs as a non-superuser on 2.43 and 2.44.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. A push whose only row is ignored answers `409` with `status: ERROR`, `importCount.ignored: 1`, `rejectedIndexes: [0]` and conflict `E8122`. As a non-superuser, a row past a data set's `openFuturePeriods: 0` (`209912`, `202611`, and the current month `202610`) answers `409 ERROR` with ``E8030 "Untimely data entry for data set <DS> and period(s): `[209912]`"`` and `rejectedIndexes: [0]`, but every `importCount` stays zero, so the rejected row is not counted `ignored`, as an `E8122` row is. The superuser's same row answers `200` (#139).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A one-row push past a data set's `openFuturePeriods: 0` (`209912`, also `202611` and the current month `202610`) answers `409 WARNING` with `importCount.ignored: 1`, `rejectedIndexes: [0]` and ``E7641 "Period: `209912` is after latest open future period: `202609` ..."`` with `object` and `property` set, as admin and as a non-superuser alike; a non-numeric value answers the same 409 shape with `E7619`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A push whose only row is ignored (non-numeric value on a NUMBER element) answers `409` with `status: ERROR`, message "An error occurred, please check import summary.", `importCount.ignored: 1`, `rejectedIndexes: [0]` and conflict `E8122`, identically with and without `dryRun=true`. The far-future lever does not fire for admin: `209912` on a data set with `openFuturePeriods: 0` answers 200 (#139); the non-superuser leg was not rerun.

**Repro (against the seeded e2e fixture, after `make dhis2-seed`):**

```bash
cat > /tmp/dv.json <<'JSON'
{"dataValues": [{"dataElement":"DEancVisit1","period":"202604","orgUnit":"NOROsloProv","value":"77"}]}
JSON

# Period 202604 lands outside `NORMonthDS1`'s open-future-period window.
curl -s -u admin:district -H 'Content-Type: application/json' \
  -o /tmp/resp.json -w '%{http_code}\n' \
  'http://localhost:8080/api/dataValueSets?dryRun=true&importStrategy=CREATE_AND_UPDATE' \
  --data @/tmp/dv.json
# 409

jq '{httpStatusCode, status, message, importCount: .response.importCount, rejectedIndexes: .response.rejectedIndexes, conflicts: .response.conflicts}' /tmp/resp.json
```

**Expected:** Either a 200 with `status=WARNING` and a populated `conflicts[]` block (so clients can branch on the status code alone), or a 4xx whose body the typical HTTP client still surfaces. Current behaviour mixes them — status is `WARNING` (process completed), `importCount` is non-zero-and-fully-ignored, every row rejected — but the HTTP code is 409, which most clients treat as a hard failure and raise.

**Actual:** The response body carries the full import summary (rich `conflicts[]` with `errorCode`, `property`, `indexes`, a human message per row). But the 409 status makes every `httpx`, `requests`, or hand-rolled client raise before the body is inspected — so the caller sees `409 Conflict: please check import summary` without the import summary.

**Impact:** Users running `d2w data aggregate push` against valid-looking data used to see a bare "please check import summary" message; the *actual* rejection reason (e.g. `E7641: Period 202604 is after latest open future period 202603 for data element X and data set Y`) was in the body but never reached them.

**Workaround in this repo:** `Dhis2ApiError.body` always carries the JSON body; `Dhis2ApiError.web_message` lazily parses it into a typed `WebMessageResponse` (see `packages/dhis2w-client/src/dhis2w_client/errors.py`). The CLI's clean-error renderer (`packages/dhis2w-core/src/dhis2w_core/cli_errors.py::_render_api_error`) extracts `importCount`, `conflicts[]`, and `rejectedIndexes[]` and prints one line per conflict with `errorCode` / `property` / `value`. `d2w data aggregate push` against a rejected row now surfaces the actual E7641-level reason.

**Expected improvement:** `/api/dataValueSets` returns 200 when `status=WARNING` (process completed, some rows rejected) and reserves 4xx for process failures. OR: the DHIS2 error-body convention is documented so client libraries know to parse the body on 409 rather than raise.

**How to know it's fixed:** Either the status code changes, or the body-on-4xx convention lands in the API reference — and `dhis2w-client`'s `get_raw`/`post_raw` gains the matching parse-on-4xx branch.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_6_live_verifier`

---

### 50. `POST` / `DELETE /api/dataValues` has no `attributeOptionCombo` query param — the attribute option combo is addressed by `cc` + `cp`

**Observed on:** v41 / v42 / v43 (generated OpenAPI `dhis2w_client.generated.v{41,42,43}.openapi.json`, path `/api/dataValues/`), 2026-07-11.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three: the declared parameters are `["cc","co","comment","cp","de","ds","followUp","force","ou","pe","value"]` with nothing containing `attribute` or `aoc`. `2.42.6` and `2.41.10` show the wire consequence: `attributeOptionCombo=oawMLLH7OjA` answers `201` and the value lands on the default AOC `HllvX50cXC0`; only `cc` + `cp` reaches the intended combination.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `#/paths/~1api~1dataValues~1/post/parameters` declares `["cc","co","comment","cp","de","ds","followUp","force","ou","pe","value"]`, and `POST /api/dataValues?...&ds=BfMAe6Itzgt&attributeOptionCombo=oawMLLH7OjA&value=7` answers 201 with the value on the default attribute option combo `HllvX50cXC0`. Against a data set with an attribute combo (`TuL8IOPzpHh`, `Project`) the ignored parameter surfaces as ``409 E8023 "Data set TuL8IOPzpHh not usable with attribute option combo(s): `[HllvX50cXC0]`"``; only `cc=idcDPkDtepR&cp=M58XdOfhiJ7` lands the value on `oawMLLH7OjA`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; `POST /api/dataValues?de=s46m5MS0hxu&pe=203801&ou=y77LiPqLMoq&co=Prlt0C1RF0s&attributeOptionCombo=BqblOcSwGey&value=13` answers 201 and the value is stored on the default attribute option combo `HllvX50cXC0`; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `POST /api/dataValues?...&ds=W42CDs00004&attributeOptionCombo=oawMLLH7OjA&value=7` answers 201 and the value is stored on `HllvX50cXC0`; `cc=idcDPkDtepR&cp=M58XdOfhiJ7` lands it on `oawMLLH7OjA`. The evidence in the document has changed: the live `/api/openapi.json` on 2.42.7 declares `POST /api/dataValues/` only as `DataValue.saveDataValueWithBody` (a `DataValueDto` JSON body, no query parameters at all), while `GET` lists `cc,co,cp,de,ou,pe` and `DELETE` lists `cc,co,cp,de,ds,force,ou,pe`. The query-parameter form the server serves and honours (201) is not described, so a client generated from the 2.42.7 document has no way to call it.

**Repro:** the query parameters the generated OpenAPI lists for `GET` / `POST` (`#saveDataValue`) / `DELETE /api/dataValues` are `de`, `pe`, `ou`, `co`, `cc`, `cp` (plus `ds`, `value`, `comment`, `followUp`, `force`). There is no `attributeOptionCombo` parameter:
```
# openapi.json paths./api/dataValues/#saveDataValue.post.parameters
#   -> cc, co, comment, cp, de, ds, followUp, force, ou, pe, value
```
`cc` is the attribute CategoryCombo UID; `cp` is a `;`-joined list of the attribute category-option UIDs. DHIS2 resolves the two into the attribute option combo server-side. To write a value against a specific attribute option combo you must decompose it into its category combo + option UIDs — the endpoint never accepts the resolved AOC UID directly (contrast `/api/dataValueSets`, whose JSON body does take `attributeOptionCombo`).

**Expected:** a symmetric `aoc` / `attributeOptionCombo` query param mirroring `co` (the categoryOptionCombo), so callers holding a resolved AOC UID could pass it directly.

**Actual:** only `cc` + `cp` are accepted; passing a resolved AOC UID as `cc` silently addresses the wrong thing (`cc` is read as a CategoryCombo UID, not a CategoryOptionCombo UID), so the value lands under the wrong attribute combo or the request errors.

**Workaround in this repo:** `set_data_value` / `delete_data_value` take `attribute_combo` (→ `cc`) + `attribute_options` (→ `cp`, `;`-joined) and require the two together; the CLI exposes `--attribute-combo`/`--cc` + `--attribute-option`/`--cp`, and the MCP tools mirror the pair (`packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/aggregate/{service,cli,mcp}.py`). The `/api/dataValueSets` push path is unaffected — its JSON body carries `attributeOptionCombo` directly.

**How to know it's fixed:** `/api/dataValues` gains an `attributeOptionCombo` (or `aoc`) query param, at which point callers holding a resolved AOC UID can pass it without decomposing into `cc` + `cp`.

---

### 84. `importStrategy=CREATE` on `/api/dataValueSets` overwrites a live value instead of conflicting

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`). Login as
`admin/district`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** v43-only for the overwrite; on `2.41.10` and `2.42.6` the collision protection exists and the diagnostic does not. Both of those majors answer `200 SUCCESS` with `importCount {imported:0,updated:0,ignored:1}` and `conflicts: []`, leaving the stored value untouched — a silent refusal that names nothing, where the entry's own complaint is that `2.43.1` overwrites instead.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 behaviour. `POST /api/dataValueSets?importStrategy=CREATE` on a tuple holding a value answers `200 SUCCESS {imported:0,updated:1,ignored:0,deleted:0}` with no conflict, and the stored value is overwritten (12 to 40).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `importStrategy=CREATE` over a value written moments earlier answers `200` with `{"imported":0,"updated":1,"ignored":0,"deleted":0}` and the value reads back `"40"`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. `importStrategy=CREATE` over a live value answers `200 SUCCESS {imported:0,updated:0,ignored:1,deleted:0}` with `conflicts: []` and the value stays `10`. The response carries `rejectedIndexes: [0]`, so the refused row is identified by index, but no conflict says why.

**Repro:**

```bash
DS=BfMAe6Itzgt; DE=s46m5MS0hxu; COC=Prlt0C1RF0s; OU=y77LiPqLMoq; PE=202601

# Write a value.
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d "{\"dataSet\":\"$DS\",\"period\":\"$PE\",\"orgUnit\":\"$OU\",\"dataValues\":[
       {\"dataElement\":\"$DE\",\"categoryOptionCombo\":\"$COC\",\"value\":\"10\"}]}"
# -> importCount {"imported":0,"updated":1,"ignored":0,"deleted":0}

# Re-post the SAME tuple with importStrategy=CREATE.
curl -s -u admin:district -X POST \
  "http://localhost:8080/api/dataValueSets?importStrategy=CREATE" \
  -H 'Content-Type: application/json' \
  -d "{\"dataSet\":\"$DS\",\"period\":\"$PE\",\"orgUnit\":\"$OU\",\"dataValues\":[
       {\"dataElement\":\"$DE\",\"categoryOptionCombo\":\"$COC\",\"value\":\"40\"}]}"
# -> importCount {"imported":0,"updated":1,"ignored":0,"deleted":0}

# Read it back.
curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataSet=$DS&orgUnit=$OU&period=$PE"
# -> the value is "40": CREATE replaced a value that already existed
```

**Expected:** `CREATE` means create. A tuple that already carries a value should be refused,
or at minimum counted `ignored` with a conflict, the way
`POST /api/tracker?importStrategy=CREATE` answers `409 E1030 "... already exists"` for an
event UID that is taken.

**Actual:** the value is overwritten and the summary is indistinguishable from an
unparameterised `CREATE_AND_UPDATE` post. The parameter is accepted and has no effect on
this endpoint.

**Impact:** the aggregate endpoint offers no collision protection at all, so the two data
surfaces disagree about what the same parameter means. A client that relies on `CREATE` to
make an accidental re-send fail loudly, which is exactly what the FHIR forwarder relies on
for tracker events, gets a silent last-write-wins on the aggregate side, with no way to
learn from the response that anything was clobbered (compounded by #85).

**Workaround in the dhis2w-fhir pack:** none in code. [the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) records
this as the reason the FHIR forwarder's aggregate leg cannot detect an overwrite, and
designs the overwrite report off our own spool instead.

**How to know it's fixed:** the second post above returns a conflict, or
`importCount.ignored` is `1` with a conflict naming the existing value.

**Verifier:** none yet.

---

### 85. `/api/dataValueSets` `importCount` never reports `imported`, so a create is indistinguishable from a correction

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** v43-only. `2.42.6` and `2.41.10` meet the entry's own fix criterion — `{"imported":1,"updated":0,...}` on a virgin tuple and `updated:1` on the second post — while `2.43.1` still reports `imported:0` on every accepted post.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 behaviour. A first write on a tuple with no row and no tombstone reports `{imported:0,updated:1}`, the same as the second write, and `dryRun=true` reports the same. Four of the sweep's batches hit it independently while writing fresh fixtures.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. A first write on a tuple with no row and no tombstone (`203701`) reports `{"imported":0,"updated":1,"ignored":0,"deleted":0}`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. A first write on a tuple with no row and no tombstone reports `{imported:1,updated:0}`, the second post `{imported:0,updated:1}`, and a `dryRun=true` on a virgin tuple reports `imported:1`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, seen in passing by three batches: every first write on a fresh tuple (fresh data elements, `dryRun=true` included) reported `{imported:0, updated:1}`; the dry run did not persist (`/api/dataValues` answered `404 E1005` afterwards).

**Repro:**

```bash
DS=BfMAe6Itzgt; DE=s46m5MS0hxu; COC=Prlt0C1RF0s; OU=y77LiPqLMoq

# Pick a period nothing has ever been written for.
curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataSet=$DS&orgUnit=$OU&period=202602&includeDeleted=true"
# -> {"dataValues":[]}   (nothing there, not even a tombstone)

curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d "{\"dataSet\":\"$DS\",\"period\":\"202602\",\"orgUnit\":\"$OU\",\"dataValues\":[
       {\"dataElement\":\"$DE\",\"categoryOptionCombo\":\"$COC\",\"value\":\"11\"}]}"
# -> "importCount":{"imported":0,"updated":1,"ignored":0,"deleted":0}
```

**Expected:** `imported: 1` for a value that did not exist, `updated: 1` for one that did.
The two counters exist precisely to tell those apart, and `/api/tracker` does tell them
apart (`stats.created` versus `stats.updated`).

**Actual:** every accepted data value is counted `updated`, including a genuinely first
write on a tuple with no row and no tombstone behind it. `imported` was `0` on every
observed post, and the same was reached independently from the deletion side: a first-ever
write of a data value also reported `{"updated": 1}`.

**Impact:** an import summary cannot answer "did I create this or overwrite something?". Any
caller reconciling counts - a forwarder, a migration, a nightly sync - has to read the target
back before writing to learn what it is about to do. Combined with #84 there is no
wire-level defence against a silent clobber at all.

**Workaround in the dhis2w-fhir pack:** none in code. [the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) records
that the spool, not the import summary, is where an aggregate overwrite has to be detected.

**How to know it's fixed:** the post above returns `"imported":1,"updated":0`.

**Verifier:** none yet.

---

### 86. Blank values mean opposite things on the two data surfaces: erasure on `/api/tracker`, `E8120` on `/api/dataValueSets`

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Version sensitivity, unresolved:** only `2.43.1` was tested. Historically an empty value on
`/api/dataValueSets` was understood to mean delete. If `2.41` or `2.42` still deletes, this
entry needs a per-version table, because the same correcting payload would erase on one
major and be refused on another.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three, with the aggregate code per-major: `E8120 "Value #0 value is required"` on `2.43.1`, and `E7618 "Data value or comment not specified for data element: `<uid>`"` with `object` and `property` populated inside a `409` whose body says `WARNING` on `2.42.6` and `2.41.10`. The tracker side erases the value at `200 {updated:1}` on all three.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. On `/api/dataValueSets`, `"value":""`, `null` and an omitted key each answer `409` with status `ERROR`, `ignored:1` and `E8120 "Value #0 value is required"`. On `/api/tracker` (`importStrategy=UPDATE`), `""` answers `200 {updated:1}` and the data element disappears from the event.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. On `/api/dataValueSets`, `"value":""`, `null` and an omitted key each answer `409 WARNING` with `ignored:1` and ``E7618 "Data value or comment not specified for data element: `W42CDe00001`"`` (object and property populated), and the stored value stays. On `/api/tracker` (`importStrategy=UPDATE`) a blank value on an event created for the run (`W42CEv00001`) answers `200 {updated:1}` and the data element disappears from the event.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1. On `/api/dataValueSets`, `"value":""`, `null` and an omitted key each answer `409 ERROR` with `ignored:1` and `E8120 "Value #0 value is required"`; on `/api/tracker?importStrategy=UPDATE`, `""` answers `200 {updated:1}` and the data element disappears from the event.

**Repro:**

```bash
# Aggregate: a blank value is refused.
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d '{"dataSet":"BfMAe6Itzgt","period":"202601","orgUnit":"y77LiPqLMoq","dataValues":[
       {"dataElement":"s46m5MS0hxu","categoryOptionCombo":"Prlt0C1RF0s","value":""}]}'
# -> importCount {"ignored":1}, conflict E8120 "Value #0 value is required"
# -> identical for  "value": null  and for omitting the key entirely

# Tracker: the same blank value erases the stored one.
curl -s -u admin:district -X POST \
  "http://localhost:8080/api/tracker?importStrategy=UPDATE&async=false" \
  -H 'Content-Type: application/json' \
  -d '{"events":[{"event":"EvCorrTest1","program":"PrAncCare01","programStage":"PsAncVisit1",
       "orgUnit":"y77LiPqLMoq","enrollment":"EnCorrTest1","occurredAt":"2026-08-15",
       "status":"COMPLETED","dataValues":[{"dataElement":"DeAncDanger","value":""}]}]}'
# -> 200, stats {"updated":1}; DeAncDanger is now absent from the event
```

**Expected:** one meaning for a blank value across the data surfaces - either "erase this" on
both, or "invalid, say so" on both.

**Actual:** the same JSON literal erases on `/api/tracker` and is a hard `E8120` refusal on
`/api/dataValueSets`. `null` behaves as `""` does on each surface.

**Impact:** a client that models "the submitter cleared this answer" has to branch on which
DHIS2 endpoint it is about to talk to, and the aggregate branch has no erase verb at all
short of `importStrategy=DELETE`, which is a soft delete with the metadata-lifecycle
consequences in #2 and #87.

**Workaround in the dhis2w-fhir pack:** none in code. [the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) requires a
correcting payload to carry complete state on both surfaces, so a cleared answer is always
an explicit value rather than an omission.

**How to know it's fixed:** the two posts above agree - both refuse, or both erase.

**Verifier:** none yet.

---

### 87. `importStrategy=DELETE` of a data value that was never written materialises a tombstone carrying the payload's value

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** v43-only. `2.42.6` and `2.41.10` materialise nothing — `200 SUCCESS {imported:0,updated:0,ignored:1,deleted:0}` and the `includeDeleted=true` read stays `{"dataValues":[]}`, the entry's own fix criterion — while `2.43.1` still materialises the row carrying the payload's value.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 behaviour. `importStrategy=DELETE` of a never-written tuple answers `200 SUCCESS {deleted:1}` and materialises a `deleted:true` row carrying the payload's value `1`. The data element then refuses metadata deletion with `E4030 "...associated with another object: DataValue"`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. The data element must belong to a data set: one in no data set answers `409 E8003 "Data set detection failed, found no set for data element(s)"` before the tombstone path is reached.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `importStrategy=DELETE` of a value never written for a data element staged in its own data set answers `status: SUCCESS` with `deleted: 1`, and a tombstone carrying the payload's value `"1"` reads back with `deleted: true`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. `importStrategy=DELETE` of a never-written tuple answers `SUCCESS {imported:0,updated:0,ignored:1,deleted:0}` (with `rejectedIndexes: [0]`) and the `includeDeleted=true` read stays `{"dataValues":[]}`.

**Repro:**

```bash
# A data element whose data set has never held a value for this period.
DE=W4cDelTest2; OU=y77LiPqLMoq; PE=202512

curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataElement=$DE&orgUnit=$OU&period=$PE&includeDeleted=true"
# -> {"dataValues":[]}   nothing exists, not even a tombstone

# Delete something that is not there.
curl -s -u admin:district -X POST \
  "http://localhost:8080/api/dataValueSets?importStrategy=DELETE" \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"$PE\",\"orgUnit\":\"$OU\",\"value\":\"1\"}]}"
# -> status OK, importCount {"deleted": 1}

curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataElement=$DE&orgUnit=$OU&period=$PE&includeDeleted=true"
# -> {"dataValues":[{"value":"1","created":"2026-08-15T15:29:26.128","deleted":true, ...}]}

# The parent data element is now permanently undeletable, per #2.
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  -X DELETE "http://localhost:8080/api/dataElements/$DE"
# -> 409   E4030 "associated with another object: DataValue"
```

**Expected:** deleting a value that does not exist is a no-op. Either `deleted: 0`, or an
`ignored` count with a conflict saying there was nothing there.

**Actual:** a fresh row is written, `created` stamped at the moment of the delete, carrying
the *request payload's* `value` - a value the instance never held - and flagged
`deleted: true`. `importCount` reports `deleted: 1`, so the caller is told it deleted
something.

**Impact:** strictly worse than #2, which at least requires the data to have existed. A
spurious or replayed delete permanently blocks deletion of the parent data element for data
that was never there, and fabricates a value in the deleted-row history that no submitter
ever asserted. Deletion becomes a one-way ratchet on metadata lifecycle: a client that
issues deletes speculatively will slowly make its own metadata unremovable.

**Workaround in the dhis2w-fhir pack:** none in code yet. [the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) makes
"read before you delete" a requirement of the aggregate withdrawal slice for exactly this
reason, and orders that slice after the event one because of it.

**How to know it's fixed:** the delete above returns `deleted: 0` (or an `ignored` conflict)
and the subsequent `includeDeleted=true` read stays empty.

**Verifier:** none yet.

---

### 88. Inline `"deleted": true` on a data value soft-deletes it but is counted as `updated`, never `deleted`

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** v43-only. `2.42.6` and `2.41.10` count the inline `"deleted": true` as `{"imported":0,"updated":0,"ignored":0,"deleted":1}` and soft-delete the row, the entry's own fix criterion, while `2.43.1` still counts `updated:1` and leaves `deleted` at 0.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 behaviour. An inline `"deleted": true` soft-deletes the row and is counted `{imported:0,updated:1,ignored:0,deleted:0}`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. Inline `"deleted": true` on a value written moments earlier reports `{"updated":1,"deleted":0}` and the value no longer reads back.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. Inline `"deleted": true` on a value written moments earlier reports `{imported:0,updated:0,ignored:0,deleted:1}`, and the row reads back only with `includeDeleted=true`, flagged `deleted: true`.

**Repro:**

```bash
DE=W4cDelTest1; OU=y77LiPqLMoq; PE=202604

# Write a value under the default strategy.
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"$PE\",\"orgUnit\":\"$OU\",\"value\":\"7\"}]}"

# Now flag it deleted inline, still under the default strategy.
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"$PE\",\"orgUnit\":\"$OU\",
       \"value\":\"7\",\"deleted\":true}]}"
# -> importCount {"imported":0,"updated":1,"ignored":0,"deleted":0}

curl -s -u admin:district \
  "http://localhost:8080/api/dataValueSets.json?dataElement=$DE&orgUnit=$OU&period=$PE"
# -> {"dataValues":[]}          it really is soft-deleted
```

**Expected:** `importCount.deleted` counts it, the way `importStrategy=DELETE` does for the
same stored outcome.

**Actual:** the row is soft-deleted and the summary reports `updated: 1`. `deleted` stays
`0`. Two different requests produce the same stored state and two different summaries, and
because `updated` is also what a plain create reports (#85), the counter carries almost no
information at all.

**Impact:** a caller reconciling counts cannot distinguish a withdrawal from an overwrite
from a create. Anything auditing "how many values did this run remove?" from the import
summary is reading a number structurally incapable of answering.

**Workaround in the dhis2w-fhir pack:** the FHIR forwarder never sends inline `deleted`; the withdrawal
design in [the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) uses `importStrategy=DELETE` and records the
outcome in the receipt's own sidecar rather than trusting the counters.

**How to know it's fixed:** the second post above reports `"deleted":1`.

**Verifier:** none yet.

---

### 112. `atomicMode` on `POST /api/dataValueSets` has no effect: a partly invalid import commits the valid rows under `ALL` and `OBJECT` alike

DHIS2 documents `atomicMode=ALL` (the default) as rejecting the whole data value set
import when any row is rejected, and `OBJECT` as committing the rows that pass. Observed,
a two-row payload with one valid row and one row that fails value-type validation commits
the valid row and ignores the other under both modes, on both majors. The switch changes
nothing.

**Observed on:** DHIS2 2.42.7-SNAPSHOT (`play.im.dhis2.org/dev-2-42`) and 2.43
(`play.im.dhis2.org/dev-2-43`), 2026-09-05.

**Status per major (local stacks, 2026-09-07):** STILL on `2.42.6.0` and `2.43.1.0`: under `atomicMode=ALL` and `atomicMode=OBJECT` alike the valid row is committed and the invalid one is `ignored`, read back after each leg. Not run on `2.41.9.1`.

**Status (2026-09-11):** STILL in effect on all three, with the HTTP code tracking whether any row landed rather than the strategy: `2.43.1` answers `200 status: WARNING` on a mixed batch where `2.42.6` and `2.41.10` answer `409 status: WARNING` on the same shape, and all three commit the valid row under `atomicMode=ALL` and `atomicMode=OBJECT` alike.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `atomicMode=ALL` and `atomicMode=OBJECT` both answer `200 status: WARNING, updated: 1, ignored: 1` (`E8122` on the invalid row), and the valid row reads back committed.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A two-row payload (valid `31` / `32` and non-numeric `x`) answers `409 WARNING` under `atomicMode=ALL` (`imported:1, ignored:1`) and `atomicMode=OBJECT` (`updated:1, ignored:1`) alike, each with `E7619` on index 1, and the valid row reads back committed after each leg.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, unchanged from 2.43.1. A two-row payload (one valid, one `"x"` on a NUMBER element) answers `200 status: WARNING, {updated:1, ignored:1}`, `rejectedIndexes:[1]`, `E8122` under `atomicMode=ALL` and `atomicMode=OBJECT` alike, and the valid row reads back committed after each leg (`["31"]`, then `["32"]`).

**Repro** (Sierra Leone demo; `fClA2Erf6IO` is numeric; pick a `value` the instance does
not already hold, because an unchanged value is reported as ignored too):

```bash
for MODE in ALL OBJECT; do
  curl -s -u admin:district -H 'Content-Type: application/json' \
    "https://play.im.dhis2.org/dev-2-42/api/dataValueSets?atomicMode=$MODE" \
    -d '{"dataValues":[
      {"dataElement":"fClA2Erf6IO","categoryOptionCombo":"Prlt0C1RF0s","period":"202603","orgUnit":"DiszpKrYNg8","value":"31"},
      {"dataElement":"fClA2Erf6IO","categoryOptionCombo":"Prlt0C1RF0s","period":"202602","orgUnit":"DiszpKrYNg8","value":"x"}]}' \
    | jq '{status, importCount: .response.importCount}'
done
```

**Expected:** `ALL` answers `importCount.updated = 0` and leaves the stored value alone;
`OBJECT` answers `updated = 1, ignored = 1`.

**Actual:** both modes answer `{"status":"WARNING","importCount":{"imported":0,"updated":1,"ignored":1,"deleted":0}}`
and `GET /api/dataValues?de=fClA2Erf6IO&pe=202603&ou=DiszpKrYNg8&co=Prlt0C1RF0s` reads
back the new value. v42 wraps the summary in HTTP 409 (entry #6); v43 answers 200.

**Workaround in this repo:** none possible on the client side. `DataValuesAccessor.stream`
forwards `atomic_mode` unchanged so a build that honours it gets the documented behaviour;
`docs/api/data-values.md` and `examples/client/data_values_import_atomic.py` state the
observed behaviour and tell callers not to rely on `ALL` to keep a partly invalid import
out.

**Verifier:** `examples/client/data_values_import_atomic.py` prints both summaries.

---

### 129. `POST /api/dataValueSets?dryRun=true` answers 500 `DataEntryGroup.values() because "valid" is null` for five of one data set's nineteen data elements

**What a caller is trying to do.** Validate a data value set before importing it - the whole point
of `dryRun=true` - and get back an import summary saying whether DHIS2 would take it.

**Observed on:** DHIS2 `2.43.2-SNAPSHOT` (revision `9d68e60`, `https://play.im.dhis2.org/dev-2-43`,
DHIS 2 Demo - Sierra Leone). Login as `admin/district`.

**Status (2026-09-26):** STILL on `2.43.3-SNAPSHOT` (`https://play.im.dhis2.org/dev-2-43`), and absent on `2.42.7-SNAPSHOT` (`https://play.im.dhis2.org/dev-2-42`): the same one-value dry-run posts for `TLSChlBcw7L` (`TRUE_ONLY`) and `sJWqKsx0ghX` (`LONG_TEXT`) answer 500 with the same message on the first and an import summary with status `OK` on the second, so it is a 2.43 regression. The organisation unit does not matter: a facility, `DiszpKrYNg8` (Ngelehun CHC), answers 500 exactly as the root `ImspTQPwCqd` does. `BOOLEAN`, `DATE`, `TIME` and option-set elements of the same data set answer 200 in the same run. Met through a guide generated against `dev-2-43`, whose own worked example of `V8MHeZHIrcP` answers these elements: forwarding all 64 of the guide's examples as a dry run stopped at that one receipt with 41 not posted, and set aside, the other 63 posted with none rejected.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL (play `dev`, dry run). One-value dry runs for `TLSChlBcw7L`, `UMJym1vYPSu`, `MJYalhqFsHK`, `sJWqKsx0ghX` and `uF1DLnZNlWe` (`V8MHeZHIrcP`, `2025`, `ImspTQPwCqd`) answer `500 "Cannot invoke \"org.hisp.dhis.datavalue.DataEntryGroup.values()\" because \"valid\" is null"`, and `uZJkd96hYCm` answers `200 SUCCESS`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL (dry run, play `dev` rev `1de7caa`). One-value dry runs for `TLSChlBcw7L`, `UMJym1vYPSu`, `MJYalhqFsHK`, `sJWqKsx0ghX` and `uF1DLnZNlWe` (`V8MHeZHIrcP`, `2025`, `ImspTQPwCqd`) answer `500 "Cannot invoke \"org.hisp.dhis.datavalue.DataEntryGroup.values()\" because \"valid\" is null"`, and `uZJkd96hYCm` answers `200 SUCCESS`. The data set does not exist in the local seed.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL, on play `stable-2-43-2` (rev `13927ae`, the same build): dry runs for `TLSChlBcw7L`, `UMJym1vYPSu`, `MJYalhqFsHK`, `sJWqKsx0ghX` and `uF1DLnZNlWe` each answer `500 "Cannot invoke \"org.hisp.dhis.datavalue.DataEntryGroup.values()\" because \"valid\" is null"`, and the control `uZJkd96hYCm` answers 200.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on `2.42.7-SNAPSHOT`. On play `stable-2-42-7`, one-value dry runs for all nineteen elements of `V8MHeZHIrcP` (`2025`, `ImspTQPwCqd`, value `true`) answer 200 or a 409 import summary; `TLSChlBcw7L`, `UMJym1vYPSu`, `MJYalhqFsHK`, `sJWqKsx0ghX` and `uF1DLnZNlWe` each answer `200 SUCCESS imported:1`, and nothing answers 500. A local `TRUE_ONLY` and `LONG_TEXT` element dry-run at 200 too.

**Repro (against the seeded demo database):**

```bash
BASE=https://play.im.dhis2.org/dev-2-43

# `TLSChlBcw7L` is a TRUE_ONLY data element of `V8MHeZHIrcP` (Facility Assessment).
curl -s -u admin:district -H 'Content-Type: application/json' \
  -X POST "$BASE/api/dataValueSets?dryRun=true&importStrategy=CREATE_AND_UPDATE" \
  -d '{"dataSet":"V8MHeZHIrcP","period":"2025","orgUnit":"ImspTQPwCqd","dataValues":[{"dataElement":"TLSChlBcw7L","categoryOptionCombo":"HllvX50cXC0","value":"true"}]}'
# {"httpStatus":"Internal Server Error","httpStatusCode":500,"status":"ERROR",
#  "message":"Cannot invoke \"org.hisp.dhis.datavalue.DataEntryGroup.values()\" because \"valid\" is null"}

# The same post for `uZJkd96hYCm` - TRUE_ONLY, same data set, same combo, same value - answers 200.
curl -s -u admin:district -H 'Content-Type: application/json' \
  -X POST "$BASE/api/dataValueSets?dryRun=true&importStrategy=CREATE_AND_UPDATE" \
  -d '{"dataSet":"V8MHeZHIrcP","period":"2025","orgUnit":"ImspTQPwCqd","dataValues":[{"dataElement":"uZJkd96hYCm","categoryOptionCombo":"HllvX50cXC0","value":"true"}]}'
```

Swept over all nineteen data elements of `V8MHeZHIrcP`, one value each: **5 answer 500, 14 answer
200.** The five are `TLSChlBcw7L`, `UMJym1vYPSu`, `MJYalhqFsHK` (all `TRUE_ONLY`), `sJWqKsx0ghX` and
`uF1DLnZNlWe` (both `LONG_TEXT`). Deterministic across repeats. It also reproduces on
`POST /api/dataValues` and on a `dataValueSets` body carrying no `dataSet` key at all.

**Expected.** An import summary, or a conflict naming what is wrong with the payload. A dry run
validates; it should not be able to fail differently from the import it stands in for.

**Actual.** HTTP 500 with a Java `NullPointerException` message. Nothing in the answer names the
data element, the period, or the organisation unit, so a caller draining a queue of payloads cannot
tell a poisoned one from a healthy one without bisecting.

**Not explained by:** value type (three other `TRUE_ONLY` elements of the same data set answer 200,
and a `LONG_TEXT` in a different data set does too), existing stored values (the six elements that
do hold a value for that tuple are all in the 200 group), or any readable metadata - `valueType`,
`aggregationType`, `optionSet`, `zeroIsSignificant`, data-set membership and `minMaxDataElements` are
identical across the split.

**Why it matters beyond tidiness.** One data element of one data set makes a whole corpus
unforwardable. `d2w fhir forward` drains a spool one payload at a time; a 500 is not an import
report, so the drain stops and the rest of the queue is untouched.

**Workaround applied in the dhis2w-fhir pack:** none - there is nothing a caller can do about it. The drain
stops honestly rather than guessing: it names the receipt it stopped at, states that the instance
answered 500 rather than an import report, leaves every unposted response in the queue, and exits 1
(`forward_responses` in [`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py)). A flag to skip one
poisoned payload and drain the rest is a follow-up this entry does not assume.

**How to know it's fixed:** the first post above answers 200 with an import summary.

**Verifier:** none yet.

---

### 130. `POST /api/dataValues?dryRun=true` accepts `dryRun` and writes the value anyway

**What a caller is trying to do.** Ask DHIS2 whether it would take one data value, without writing
it - the same thing `dryRun=true` means on `/api/dataValueSets`.

**Observed on:** DHIS2 `2.43.2-SNAPSHOT` (revision `9d68e60`, `https://play.im.dhis2.org/dev-2-43`,
DHIS 2 Demo - Sierra Leone). Login as `admin/district`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL (local stack). Before the post, the tuple answers `404 E1005 "Data value does not exist"`; `POST /api/dataValues?...&value=5&dryRun=true` answers `201`, and the read-back returns `["5"]`. An invented `totallyBogus=1` is accepted the same way, and `POST /api/dataValues/` declares no `dryRun` parameter.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL (local stack). Before the post the tuple answers `409 "Data value does not exist"` (#161), `POST /api/dataValues?de=W42CDe00008&...&value=5&dryRun=true` answers 201, and the read-back returns `["5"]`; an invented `totallyBogus=1` is accepted the same way. The same silent acceptance of `dryRun` on `/api/metadata` commits whole bundles (#149).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL (local stack), the first status for the 2.43 release line since the `2.43.2-SNAPSHOT` observation. Before the post the tuple answers `404 E1005 "Data value does not exist"`; `POST /api/dataValues?...&value=5&dryRun=true` answers `201` and the read-back returns `["5"]`. An invented `totallyBogus=1` is accepted the same way, and the live `/api/openapi.json` declares no `dryRun` parameter on `POST /api/dataValues/`.

**Repro (against the seeded demo database - THIS WRITES, see below):**

```bash
BASE=https://play.im.dhis2.org/dev-2-43
TUPLE="de=uZJkd96hYCm&pe=2025&ou=ImspTQPwCqd&co=HllvX50cXC0"

# Before: the tuple holds no value.
curl -s -u admin:district "$BASE/api/dataValues?$TUPLE"

# The parameter is accepted rather than refused as unknown.
curl -s -u admin:district -X POST "$BASE/api/dataValues?$TUPLE&value=true&dryRun=true"

# After: the value is stored, and `lastUpdated` moves.
curl -s -u admin:district "$BASE/api/dataValues?$TUPLE"
```

**Expected.** Either the write is skipped, as `dryRun=true` says on the sibling endpoint, or the
parameter is refused as one this endpoint does not take.

**Actual.** The parameter is accepted silently and the value is written. Observed writing
`uZJkd96hYCm = true` at `ImspTQPwCqd` / `2025` / `HllvX50cXC0` on the public demo, where the tuple
held no value before; the `DELETE` that would have restored it was refused by the permission system,
so the value is still there.

**Why it matters beyond tidiness.** `dryRun` is the parameter a caller reaches for precisely because
they are not sure the payload is safe. Two sibling endpoints that spell it the same way and mean
opposite things is the shape of mistake that only shows up on production data.

**Workaround applied in the dhis2w-fhir pack:** the forwarder only ever posts data values through
`POST /api/dataValueSets`, which honours `dryRun`, and never through `POST /api/dataValues`
(`_DATA_VALUE_SETS_PATH`, the one aggregate import path `forward_responses` posts to, in
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py)).

**How to know it's fixed:** the third read above comes back empty, or the second call is refused.

**Verifier:** none yet.

---

### 140. A data value whose data set has been deleted cannot be deleted through the API

**Observed on:** `2.43.1` rev `9cbfbf3` (local stack from the seeded v43 dump) and `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01. Not on `2.42.7` (local stack, 2026-10-27), where the delete succeeds.

**Status (2026-10-01):** new. Seen on 2.44 only so far; 2.43.1 and 2.42.6 unverified.

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** NEW. After `DELETE /api/dataSets/W43SDsFut01` (200) removed the only data set holding the element, `DELETE /api/dataValues?de=W43SDeFut01&pe=202609&ou=BNFrspDBKel` answers ``409 E8003 "Data set detection failed, found no set for data element(s): `[W43SDeFut01]`"`` and `POST /api/dataValueSets?importStrategy=DELETE` returns the same conflict, while the value still reads back `["77"]`. Re-creating a data set with the element (assigned to the value's organisation units, else E8022) made the delete succeed.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. After `DELETE /api/dataSets/W43PDsFut01` (200) removed the only data set holding the element, `DELETE /api/dataValues?de=W43PDeFut01&pe=202609&ou=y77LiPqLMoq` answers ``409 E8003 "Data set detection failed, found no set for data element(s): `[W43PDeFut01]`"``, `POST /api/dataValueSets?importStrategy=DELETE` returns the same conflict, and the value still reads back `["77"]`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE. After `DELETE /api/dataSets/W42CDs00003` (200) removed the only data set holding `W42CDe00011`, `DELETE /api/dataValues?de=W42CDe00011&pe=202609&ou=DiszpKrYNg8` answers 204 and the value is soft-deleted (reads back with `includeDeleted=true` as `deleted:true`); a second `importStrategy=DELETE` then answers `ignored:1`. The 2.43 `E8003` path does not exist here; the data element is still blocked by the soft-deleted row (#2).

**Repro:**

```bash
# A live value exists for <DE> at 202607 / <OU>; the only data set containing <DE> is deleted:
curl -s -u admin:district -X DELETE http://localhost:8080/api/dataSets/<DS>
# 200
curl -s -u admin:district -X DELETE 'http://localhost:8080/api/dataValues?de=<DE>&pe=202607&ou=<OU>'
# 409 E8003 "Data set detection failed, found no set for data element(s): `[<DE>]`"
# POST /api/dataValueSets?importStrategy=DELETE with the same row: conflict E8003 as well
```

**Expected:** either the data set delete is refused while values exist for its elements, or a value
whose element belongs to no data set can still be deleted.

**Actual:** the data set delete succeeds, and afterwards the value can only be removed by creating
a data set that contains the element again.

**Impact:** a teardown that deletes metadata before data leaves rows no API call can remove, and
those rows then block deleting the data element and the organisation unit (#2). It is related to #2
and #127 but the mechanism differs: here the metadata delete succeeds and orphans the data.

**Workaround in this repo:** none; delete data values before the data set that holds their element.

**How to know it's fixed:** the `DELETE /api/dataValues` above answers 204, or the data set delete
answers 409.

---

### 161. 2.42.7 answers a read of a data value that does not exist with 409 and no error code

`GET /api/dataValues` for a tuple with no stored value answers
`409 {"status":"ERROR","message":"Data value does not exist"}`, with no `errorCode`. 2.43.2 and 2.44
answer the same read with `404 E1005 "Data value does not exist"`.

**Observed on:** `2.42.7` rev `633b694` (local stack), 2026-10-27, on fresh tuples of data elements
created for the #130 and #140 checks. `2.43.2` (local stack, 2026-10-27) and 2.44 `c48aedc` answer 404.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, seen by the v42 aggregate batches in passing.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE: the same read answers `404 E1005 "Data value does not exist"`.

**Repro:**

```bash
# Any tuple with no stored value, for example a period nothing was ever written for:
curl -s -u admin:district -w '\n%{http_code}\n' \
  'http://localhost:8080/api/dataValues?de=s46m5MS0hxu&pe=190001&ou=DiszpKrYNg8&co=Prlt0C1RF0s'
# 2.42.7        -> {"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR","message":"Data value does not exist"}  409
# 2.43.2 / 2.44 -> 404 with "errorCode":"E1005"
```

**Expected:** 404 with an error code, as 2.43.2 and 2.44 answer; a missing resource is not a
conflict.

**Actual:** 409 with no `errorCode`.

**Impact:** a client that treats 404 as "absent" and 409 as "refused" reads an absent value as a
refused request on 2.42.7, and has nothing but the message text to tell the two apart.

**Workaround in this repo:** none.

**How to know it's fixed:** the read above answers 404 on a 2.42 release.

---

### 162. An identical `POST /api/dataValueSets` counts as `updated` and rewrites `storedBy` on 2.43, where 2.41 and 2.42 ignore it

**Observed on:** local stacks, 2026-10-31.

**Status on 2.41.10 and 2.42.7 (2026-10-31):** NOT PRESENT. Re-posting 116 identical values answers `importCount` `{"imported": 0, "updated": 0, "ignored": 116, "deleted": 0}`, and `storedBy` stays the user who first wrote them.

**Status on 2.43.2 (2026-10-31):** YES. The same re-post answers `{"imported": 0, "updated": 116, "ignored": 0, "deleted": 0}`, and `storedBy` becomes the user who re-posted.

**Status on 2.44:** not retested.

**Repro (against the seeded demo database, with a second user who may write at the organisation unit):**

```bash
BODY='{"dataSet":"BfMAe6Itzgt","period":"202609","orgUnit":"M9q1wOOsrXp","dataValues":[{"dataElement":"s46m5MS0hxu","categoryOptionCombo":"Prlt0C1RF0s","value":"12"}]}'
curl -s -u clerk:password -H 'Content-Type: application/json' -X POST "http://localhost:8080/api/dataValueSets" -d "$BODY"
curl -s -u admin:district -H 'Content-Type: application/json' -X POST "http://localhost:8080/api/dataValueSets" -d "$BODY" | jq .response.importCount
curl -s -u admin:district "http://localhost:8080/api/dataValueSets?dataSet=BfMAe6Itzgt&period=202609&orgUnit=M9q1wOOsrXp" | jq '.dataValues[].storedBy'
```

**Expected.** A value that did not change is reported the same way on every release, and does not change who is recorded as having entered it.

**Actual.** 2.43.2 reports a write that changed no value as an update and replaces the author, so `storedBy` names whoever re-sent the data last rather than whoever entered it. 2.41.10 and 2.42.7 leave both alone.

**Impact.** A retried capture or a re-run import silently reattributes data on 2.43. On 2.41 and 2.42 a test that re-posts identical values and reads `storedBy` reads the first author, which looks like the second post used the wrong credentials.

**Workaround in this repo.** None needed: `dhis2w_fhir_engine.facade.delivery` keeps the receipt's own `submitted_by`, and the facade's live proofs post fresh values.

### 163. Writing a data value needs sharing on the data element on 2.41 and 2.42, and not on 2.43 or 2.44

**Observed on:** local stacks, 2026-10-31, with a capture-only user holding `F_DATAVALUE_ADD`, write sharing on the data set and on its category options, and a capture scope on the organisation unit. The data elements have public access `--------`.

**Status on 2.41.10 and 2.42.7 (2026-10-31):** Refused: `409` with `E7610 Data element not found or not accessible` for every data element, until the user has sharing on them.

**Status on 2.43.2 (2026-10-31):** YES. Accepted with no sharing on the data elements: all 116 values written.

**Status on 2.44 (2026-10-31):** Accepted the same way. It is not counted in the status table, which holds that column at its last full run.

**Repro (against the seeded demo database, as that user):**

```bash
curl -s -u clerk:password -H 'Content-Type: application/json' -X POST "http://localhost:8080/api/dataValueSets" \
  -d '{"dataSet":"BfMAe6Itzgt","period":"202609","orgUnit":"M9q1wOOsrXp","dataValues":[{"dataElement":"s46m5MS0hxu","categoryOptionCombo":"Prlt0C1RF0s","value":"12"}]}' \
  | jq '.response.conflicts'
```

**Expected.** One rule across releases, and a release note where it changes. Which of the two is intended is for DHIS2 to say.

**Actual.** A user who cannot see a data element can write values to it on 2.43 and 2.44, and cannot on 2.41 and 2.42. The same deployment changes behaviour on upgrade with nothing stating it.

**Impact.** A deployment that scopes data entry by data element sharing loses that scope on upgrading to 2.43.

**Workaround in this repo.** None needed: under `read_as_caller` and `d2w fhir serve --auth dhis2` a capture goes under the caller's credentials, so whichever rule a release applies is what the caller meets.

## Aggregate data entry rules: periods, category option combos and data sets

**Summary.** The rules that decide whether an aggregate value is accepted are stricter on 2.43 and report less. A data element in several data sets aborts the whole chunk, the default category option combo is refused even with `force=true`, conflicts drop the `object` and `property` that name the failing value, `E8032` names neither the category option nor the window that closed, a top-level `dataSet` key renders the period as null in later conflicts, and a superuser skips the open-future-periods check. A client cannot learn from the refusal which value to fix, and cannot rely on a superuser test to predict what a data entry user may write.

**Versions affected:** 2.41.10 (1 of 6), 2.42.7 (2 of 6), 2.43.2 (5 of 6), 2.44-SNAPSHOT `c48aedc` (5 of 6). Not retested or inconclusive: 2 on 2.41.10. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#35](#35-v43-post-apidatavaluesets-aborts-the-whole-chunk-when-a-de-belongs-to-multiple-datasets), [#41](#41-v43-e8023--e8024-strict-cocaoc-matching-on-post-apidatavaluesets--forcetrue-doesnt-bypass), [#76](#76-v43-aggregate-conflicts-no-longer-name-the-offending-object-e8122-drops-object-and-property), [#125](#125-a-top-level-dataset-key-on-a-apidatavaluesets-payload-makes-every-later-import-answer-409-e7644-with-the-period-rendered-as-null-and-a-freshly-created-data-set-is-invisible-to-the-open-periods-check-for-about-two-minutes), [#139](#139-a-superuser-is-exempt-from-the-open-future-periods-check-on-apidatavaluesets), [#164](#164-e8032-untimely-data-entry-names-neither-the-category-option-that-closed-nor-the-window-it-closed-on-and-a-window-ending-inside-a-period-closes-the-whole-period).

### 35. v43: `POST /api/dataValueSets` aborts the whole chunk when a DE belongs to multiple datasets

**STATUS:** STILL PRESENT (verified 2026-05-12 on v43 docker image `dhis2/core:2.43.0.0`) — error code observed in conflicts is `E8002` (not `E7144` as the original repro reported). Live verifier `test_bug_35_live_verifier` creates the bug condition (probe DataSet referencing an existing DE) and asserts the 409 conflict. Workaround in `infra/scripts/seed/loader.py::import_data_values` remains active.

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:2.43.0.0` from Docker Hub, `make dhis2-run DHIS2_VERSION=v43`). Login as `admin/district`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL (`E8002 "Data set detection failed, found multiple sets"`), with one caveat for the repro: the rebuilt seed has two data sets and no data element in more than one, so the ambiguity has to be staged (a probe data set over an existing data element) before the import shows it. `DELETE /api/dataValues` answers the same 409 while the data element is ambiguous.

**Status (2026-09-11):** v43-only, confirmed from both sides: `E8002 "Data set detection failed, found multiple sets"` on `2.43.1`, while the same envelope-less payload over a deliberately two-data-set data element imports `200 imported:1` on `2.42.6` and `2.41.10`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. With a probe data set staged over `s46m5MS0hxu`, the envelope-less import answers `409` with conflict ``E8002 "Data set detection failed, found multiple sets: `[BfMAe6Itzgt, W44ADsPrb01]`"`` (the arguments are now wrapped in backticks); the same payload with `"dataSet":"BfMAe6Itzgt"` answers `200`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `test_bug_35_live_verifier` passes against the restored seed: an envelope-less import over a data element staged into a second data set answers `409` with `E8002`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. An envelope-less import over `W42CDe00003`, which sits in `W42CDs00001` and `W42CDs00002`, answers `200 imported:1` and the update `updated:1`, with no `E8002`.

**Repro (against any v43 instance with the Sierra Leone seed):**

```bash
# Pick an aggregate DE that belongs to two or more datasets — most of the
# Sierra Leone immunization DEs satisfy this (BCG, OPV, Penta, Measles
# all live in both EPI Stock and Child Health datasets).
DE=$(curl -sf -u admin:district 'http://localhost:8080/api/dataElements?fields=id,dataSetElements&pageSize=200' \
  | python3 -c "import json,sys
de=[e for e in json.load(sys.stdin)['dataElements'] if len(e.get('dataSetElements') or [])>1]
print(de[0]['id'])")

OU=$(curl -sf -u admin:district 'http://localhost:8080/api/organisationUnits?fields=id&pageSize=1' \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['organisationUnits'][0]['id'])")

# POST a single value with no envelope `dataSet`. v43 tries to auto-target
# the dataset and aborts the entire chunk because the DE is in two.
curl -sf -u admin:district -X POST 'http://localhost:8080/api/dataValueSets' \
  -H 'Content-Type: application/json' \
  -d "{\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"202401\",\"orgUnit\":\"$OU\",\"categoryOptionCombo\":\"HllvX50cXC0\",\"attributeOptionCombo\":\"HllvX50cXC0\",\"value\":\"42\"}]}"
# {"httpStatus":"Conflict","httpStatusCode":409,"errorCode":"E7144",
#  "message":"Data set detection failed, found multiple sets: [TuL8IOPzpHh, BfMAe6Itzgt]"}

# Same payload with an explicit envelope dataSet succeeds.
curl -sf -u admin:district -X POST 'http://localhost:8080/api/dataValueSets' \
  -H 'Content-Type: application/json' \
  -d "{\"dataSet\":\"BfMAe6Itzgt\",\"dataValues\":[{\"dataElement\":\"$DE\",\"period\":\"202401\",\"orgUnit\":\"$OU\",\"categoryOptionCombo\":\"HllvX50cXC0\",\"attributeOptionCombo\":\"HllvX50cXC0\",\"value\":\"42\"}]}"
# {"status":"OK","importCount":{"imported":1,...}}
```

**Expected:** Either v43 keeps v42's behaviour (auto-target picks any matching dataset and proceeds), or — if strict targeting is intentional — it returns a structured 400 listing the offending DEs so callers can chunk by dataset instead of guessing. The current "abort the whole envelope on the first ambiguous DE" path is the worst possible UX: bulk imports lose 100 % of their values, the error message names two dataset UIDs but doesn't say which DE caused the ambiguity, and the only way to recover is to retry with explicit dataset scoping.

**Actual:** v43 added `DefaultDataEntryService.autoTargetDataSet` to the import pipeline (called from `DataEntryPipeline.importGroups` → `validate` → `autoTargetDataSet`). For each value with no envelope `dataSet`, it walks the DE's dataset memberships and aborts the entire group on the first DE that has more than one. v42 silently picked one of the matches and imported the value. Net effect: a 188 k-row Sierra Leone seed lands 2 rows on v43 (the two DEs that happen to be unique to one dataset) and zero `analytics_*` partition tables get built — every aggregate analytics query then fails with E7144 "relation 'analytics' does not exist".

**Impact:** Any caller that bulk-imports `dataValueSets` against a server whose DEs are referenced by more than one dataset. Affects: this repo's `infra/scripts/seed/loader.py::import_data_values` (the 188 k-row Sierra Leone fixture); also any third-party tooling that posts `{dataValues: [...]}` without an envelope `dataSet`, including DHIS2's own `dhis2-bulk-load` examples in older docs.

**Workaround in this repo:** `import_data_values` now pre-fetches `/api/dataSets?fields=id,dataSetElements[dataElement[id]]`, picks one dataset per DE (lexicographically-first id, deterministic across runs), groups the 188 k values by chosen dataset, and POSTs `{"dataSet": "<id>", "dataValues": [...]}` per chunk. Forward-compatible with v41 + v42 — explicit envelope `dataSet` has been accepted since the API existed. See `infra/scripts/seed/loader.py`.

**How to know it's fixed:** `POST /api/dataValueSets` with `{"dataValues":[{...}]}` (no envelope `dataSet`) imports DEs that belong to multiple datasets without 409, the same way v42 did.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_35_live_verifier`

---

### 41. v43: `E8023` / `E8024` strict COC/AOC matching on `POST /api/dataValueSets` — `force=true` doesn't bypass

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:2.43.0.0` from Docker Hub). Discovered while reshaping `examples/client/aggregate_bulk_grouped.py` for v43 — the v42-compatible code hardcodes the default COC + AOC (`HllvX50cXC0`) and v43 rejects every write against a DataSet or DataElement whose `categoryCombo` is non-default, even with `force=true` or `strictCategoryOptionCombos=false`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL on all three legs with `force=true` and both `strict*` flags off.

**Status (2026-09-11):** v43-only, confirmed: `2.42.6` and `2.41.10` accept the default COC and AOC at `200 imported:1` with no `E8024` / `E8023`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL on both legs with `force=true` and both `strict*` flags `false`. The default category option combo on `s46m5MS0hxu` in `BfMAe6Itzgt` answers `409 E8024`, and the default attribute option combo on `TuL8IOPzpHh` answers ``409 E8023 "Data set TuL8IOPzpHh not usable with attribute option combo(s): `[HllvX50cXC0]`"``.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL on both legs with `force=true` and both `strict*` flags `false`: the default category option combo on `s46m5MS0hxu` in `BfMAe6Itzgt` answers ``409 E8024 "Data set BfMAe6Itzgt + data element s46m5MS0hxu not usable with category option combo(s): `[HllvX50cXC0]`"``, and the default attribute option combo on `TuL8IOPzpHh` answers ``409 E8023 "Data set TuL8IOPzpHh not usable with attribute option combo(s): `[HllvX50cXC0]`"`` (as a dry run).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. The default category option combo on `W42CDe00012` (category combo `dzjKKQq0cSO`) and the default attribute option combo on `W42CDs00004` (category combo `idcDPkDtepR`) each answer `200 imported:1`, with or without `force=true`. With `strictCategoryOptionCombos=true` the same row is refused `E7634`, so on v42 the flags work.

**Repro (against a v43 instance with the seeded Sierra Leone fixture):**

```bash
# 'Child Health' (BfMAe6Itzgt) has default DataSet CC but its DEs have
# non-default CC ('dzjKKQq0cSO' = "Location and age group"). Posting with
# the default COC fails:
curl -sf -u admin:district -X POST 'http://localhost:8080/api/dataValueSets?force=true' \
  -H 'Content-Type: application/json' \
  -d '{"dataSet":"BfMAe6Itzgt","dataValues":[
        {"dataElement":"s46m5MS0hxu","period":"210701","orgUnit":"y77LiPqLMoq",
         "categoryOptionCombo":"HllvX50cXC0","attributeOptionCombo":"HllvX50cXC0","value":"10"}]}'
# 409 with conflicts:
# E8024: Data set BfMAe6Itzgt + data element s46m5MS0hxu not usable with category option combo(s): [HllvX50cXC0]

# Same payload but with the matching COC from the DE's CC succeeds:
curl -sf -u admin:district -X POST 'http://localhost:8080/api/dataValueSets?force=true' \
  -H 'Content-Type: application/json' \
  -d '{"dataSet":"BfMAe6Itzgt","dataValues":[
        {"dataElement":"s46m5MS0hxu","period":"210701","orgUnit":"y77LiPqLMoq",
         "categoryOptionCombo":"Prlt0C1RF0s","attributeOptionCombo":"HllvX50cXC0","value":"10"}]}'
# 200 OK.

# `EPI Stock` (TuL8IOPzpHh) has non-default DataSet CC. Even with the correct
# COC, the default AOC triggers E8023:
curl -sf -u admin:district -X POST 'http://localhost:8080/api/dataValueSets?force=true' \
  -H 'Content-Type: application/json' \
  -d '{"dataSet":"TuL8IOPzpHh","dataValues":[
        {"dataElement":"<any-DE-in-EPI-Stock>","period":"210701","orgUnit":"<any-OU>",
         "categoryOptionCombo":"<matching-COC>","attributeOptionCombo":"HllvX50cXC0","value":"10"}]}'
# 409: E8023 Data set TuL8IOPzpHh not usable with attribute option combo(s): [HllvX50cXC0]
```

**Expected:** Either `force=true` / `strictCategoryOptionCombos=false` / `strictAttributeOptionCombos=false` actually bypass the COC/AOC matching checks (matching v41 + v42 behaviour), or the strictness is documented as forced-on so callers stop reaching for those flags.

**Actual:** v43's `DataValueValidationService` (or successor) enforces `E8024` (COC must be in the DE's CategoryCombo) and `E8023` (AOC must be in the DataSet's CategoryCombo) unconditionally on `POST /api/dataValueSets`. The published `force` / `strictCategoryOptionCombos` / `strictAttributeOptionCombos` request flags are accepted but appear ignored for this specific pair of checks — confirmed by sending all three set to `false` and the same `force=true` and getting the identical 409. v41 + v42 accepted the default-COC / default-AOC pair silently against any DE / DataSet.

**Impact:** Any v43 caller pushing aggregate data values against DEs or DataSets with non-default category combos. v41 + v42 callers that used the default COC/AOC as a convenience hit `E8023`/`E8024` immediately on v43.

**Workaround in this repo:** `examples/client/aggregate_bulk_grouped.py` now (a) filters DataSet selection to `categoryCombo.isDefault:eq:true` so the default AOC is valid, and (b) looks up the picked DE's `categoryCombo.categoryOptionCombos[0].id` and uses it as the COC instead of hardcoding `HllvX50cXC0`. This shape works on v41/v42 (any valid COC for the DE's CC is accepted) and v43 (matches the strict check). The same example also splits the three data-values across distinct periods (`210701/210702/210703`) because v43 additionally rejects multiple values targeting the same `(DE, OU, COC, AOC, period)` key in one batch with `E8128 Value #N all affect the same data value`.

**How to know it's fixed:** `POST /api/dataValueSets?force=true` (or with `strictCategoryOptionCombos=false`/`strictAttributeOptionCombos=false`) against a v43 stack accepts `HllvX50cXC0` for a DE whose CC is non-default — matching v41 + v42 behaviour.

**Verifier:** None — covered indirectly by `examples/client/aggregate_bulk_grouped.py` passing on `make verify-examples DHIS2_VERSION=v43`.

---

### 76. v43 aggregate conflicts no longer name the offending object: `E8122` drops `object` and `property`

The same invalid data value draws structurally different conflict entries per major.
2.41/2.42 answer `status: WARNING` with `errorCode: E7619` and a conflict naming
`object` (the data element UID) and `property` (`value`). 2.43 answers
`status: ERROR` with `errorCode: E8122` and a conflict carrying **neither** field -
only an `objects: {"args": ...}` map - and no `description`. A reader of the 2.43
report knows the rule that fired but not which data element tripped it.

**Observed on:** DHIS2 2.41.10-SNAPSHOT rev `c3a425c`, 2.42.6-SNAPSHOT rev `9595934`,
2.43.2-SNAPSHOT rev `7b4cd04` (play.im.dhis2.org dev instances, 2026-08-11).

**Status per major (local stacks, 2026-09-07):** the divergence stands. `2.43.1.0` answers `status: ERROR` with an `E8122` conflict that names no `object` or `property`; `2.41.9.1` and `2.42.6.0` answer `status: WARNING` with `E7619`, `object` and `property: "value"` (the controls the entry describes).

**Status (2026-09-11):** v43-only, confirmed: `2.42.6` and `2.41.10` answer `E7619` with `object` and `property: "value"` populated, against `2.43.1`'s fieldless `E8122`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 shape. A non-numeric value answers `409 status: ERROR` with an `E8122` conflict carrying only `objects: {"args": "0-not-a-number-NUMBER-value_not_numeric"}`, with no `object` and no `property`. Conflict messages on 2.44 also wrap their arguments in backticks (`` `[HllvX50cXC0]` ``, see #35 and #41), which matters to any client that matches on the message text.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. A non-numeric value answers `409 status: ERROR` with an `E8122` conflict carrying only `objects: {"args": "0-not-a-number-INTEGER-value_not_integer"}`, with no `object` and no `property`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. A non-numeric value answers `409 status: WARNING` with ``E7619 "Value must match value type of data element `W42CDe00006`: `Data value is not numeric`"``, `object: W42CDe00006`, `property: value` and `objects: {dataElement, value: value_not_numeric}`.

**Repro:**

```bash
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/dataValueSets?dryRun=true' -d '{
    "dataSet": "BfMAe6Itzgt", "period": "202601", "orgUnit": "DiszpKrYNg8",
    "dataValues": [{"dataElement": "DUSpd8Jq3M7", "categoryOptionCombo": "pq2XI5kz2BY",
                    "value": "not-a-number"}]}'
```

**Expected:** whatever the error family, the conflict names the object it is about -
the 2.41/2.42 shape does.

**Actual (2.43):** `{"errorCode": "E8122", "objects": {"args": "..."}}` with no
`object`, no `property`, no `description`. Also note the status flip: 2.41/2.42 call
the refused value a `WARNING` inside a 409; 2.43 calls it an `ERROR`.

**Impact:** on v43 a forward rejection rollup for aggregate conflicts has no subject -
the counts and the rule survive, the data element does not. Any tooling reading
`conflict.object` silently loses it on v43.

**Workaround in the dhis2w-fhir pack:** none possible - the field is absent from the wire.
`ForwardImportIssue.subject` is `None` for these on v43, and the per-version fixture
tests ([`packages/dhis2w-fhir/tests/data/forward-409/`](https://github.com/winterop-com/dhis2w-fhir/tree/main/packages/dhis2w-fhir/tests/data/forward-409/)) pin each major's actual shape
so a change in either direction surfaces.

**Verifier:** none yet.

---

### 164. `E8032 Untimely data entry` names neither the category option that closed nor the window it closed on, and a window ending inside a period closes the whole period

Numbered #110 until 2026-10-31 alongside the program-stage #110, which kept the number as the older entry. Retest logs before that date call it "#110 `E8032`".

**What a caller is trying to do.** Post a data value set keyed to an attribute option combo, and
where DHIS2 refuses it, learn enough from the refusal to fix the payload.

**Observed on:** DHIS2 `2.43.2-SNAPSHOT` (revision `9d68e60`, `https://play.im.dhis2.org/dev-2-43`,
DHIS 2 Demo - Sierra Leone). Login as `admin/district`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL (play `dev`, dry run). `201609` answers `200 SUCCESS`, and `201610` answers `409` with ``E8032 "Untimely data entry for attribute option combo FLpJ2hYMbLO and period(s): `[201610]`"`` even though `OUUdG3sdOqb` ends `2016-10-01`; the conflict names neither the category option nor the window.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL (dry run, play `dev` rev `1de7caa`). `201609` answers `200 SUCCESS` and `201610` answers ``409 E8032 "Untimely data entry for attribute option combo FLpJ2hYMbLO and period(s): `[201610]`"`` with `importCount {imported:0,updated:0,ignored:0,deleted:0}`, although `OUUdG3sdOqb` ends `2016-10-01`; the conflict names neither the category option nor the window. The fixtures do not exist in the local seed.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL (play `stable-2-42-7`, dry run). The window rule differs from 2.43: `201609` and `201610` both answer `200 imported:1` although `OUUdG3sdOqb` ends `2016-10-01`, so on 2.42 overlap is enough and a window ending on a period's first day admits that period; `201611` and `201701` are refused, as is `201603` for `CQMZckgv9d2` (option `i4Nbp8S2G6A` starts `2016-04-01`). The refusal is ``409 WARNING E7638 "Period: `null` is not within date range of attribute option combo: `null`"`` with `object: null`, although the request named both, so on 2.42 the conflict names neither the period nor the combo, let alone the category option or the window (the same null rendering as #125's period):

```bash
curl -s -u admin:district -H 'Content-Type: application/json' -X POST \
  'https://play.im.dhis2.org/stable-2-42-7/api/dataValueSets?dryRun=true' \
  -d '{"dataSet":"lyLU2wR22tC","period":"201611","orgUnit":"ABM75Q1UfoP","attributeOptionCombo":"FLpJ2hYMbLO","dataValues":[{"dataElement":"Jw8BIUYVMGE","categoryOptionCombo":"HllvX50cXC0","value":"1"}]}'
# conflict {"errorCode":"E7638","object":null,"property":"period","value":"Period: `null` is not within date range of attribute option combo: `null`"}
```

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL (local stack, dry run, local substitute fixtures: the play fixture `OUUdG3sdOqb` has no `endDate` in the local seed). On an attribute combo whose option `W43CCo00001` runs `2016-04-01` to `2016-10-01` and a Monthly data set with `openPeriodsAfterCoEndDate: 0`, `201604` and `201609` answer `200 OK`, while `201603`, `201610` and `201611` answer ``409 E8032 "Untimely data entry for attribute option combo BQDo4ZoHMzd and period(s): `[201610]`"`` with every `importCount` zero; the conflict names neither the category option nor the window. Both ends behave as the entry describes. The superuser is not exempt from this check, while it is exempt from the open-future-periods check on the same endpoint (#139): admin gets `409 E8032` here and 200 for a far-future period.

**Repro (against the seeded demo database):**

```bash
BASE=https://play.im.dhis2.org/dev-2-43

# `OUUdG3sdOqb` ("Provide access to primary health care") ends on 2016-10-01; combo
# `FLpJ2hYMbLO` is met from it. `lyLU2wR22tC` is Monthly, with openPeriodsAfterCoEndDate 0.
curl -sf -u admin:district "$BASE/api/categoryOptions/OUUdG3sdOqb?fields=id,name,startDate,endDate"
# {"endDate":"2016-10-01T00:00:00.000","id":"OUUdG3sdOqb","name":"Provide access to primary health care"}

body() { printf '{"dataSet":"lyLU2wR22tC","period":"%s","orgUnit":"ABM75Q1UfoP","attributeOptionCombo":"FLpJ2hYMbLO","dataValues":[{"dataElement":"Jw8BIUYVMGE","categoryOptionCombo":"HllvX50cXC0","value":"1"}]}' "$1"; }

# September 2016 - the whole period is inside the window. SUCCESS.
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  "$BASE/api/dataValueSets?dryRun=true&importStrategy=CREATE_AND_UPDATE" -d "$(body 201609)"

# October 2016 - the period BEGINS on the day the option ends. 409.
curl -s -u admin:district -X POST -H 'Content-Type: application/json' \
  "$BASE/api/dataValueSets?dryRun=true&importStrategy=CREATE_AND_UPDATE" -d "$(body 201610)"
# conflict: {"errorCode":"E8032","value":"Untimely data entry for attribute option combo FLpJ2hYMbLO and period(s): `[201610]`"}
```

**Expected.** Two things. That a window ending on the first day of a period admits at least that
day - or, if it does not, that the refusal says so; and that the conflict names the category option
whose window closed and the window itself, the way `E8025` names the organisation units.

**Actual.** The whole period has to sit inside the window, both ends inclusive, so an `endDate`
anywhere inside a period closes that period entirely - `2016-10-01` refuses all of `201610`. The
same rule holds at the other end: `i4Nbp8S2G6A` starts `2016-04-01`, and `201603` is refused while
`201604` is accepted. And the conflict names only the combo UID and the period. Which of the combo's
category options closed, and on what day, is nowhere in the answer: a caller has to read
`categoryOptionCombos/{id}?fields=categoryOptions[id,startDate,endDate]` and work out the narrowest
window for themselves.

**Why it matters beyond tidiness.** The combo UID is the one piece of information the caller already
had. An import of several thousand values refused on this code tells an operator nothing they can
act on without a second round of metadata reads, and the rule that closes a period from inside is
not one a reader would guess from "startDate / endDate".

**Workaround applied in the dhis2w-fhir pack:** the generator reads `categoryOptions[].startDate,endDate` in
the same request it reads `organisationUnits` (`fetch_attribute_option_restrictions` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py)) and publishes the narrowest window of a combo's
options on the combo concept as `dhis2-valid-from` / `dhis2-valid-to`
([`packages/dhis2w-fhir/src/dhis2w_fhir/resources/attribute_combos/restrictions.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/resources/attribute_combos/restrictions.py)). The facade then
draws and grades against it ([`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/synthesize.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/synthesize.py),
`.../capture/validate.py`), so a client is told which window closed and on what day before DHIS2
ever sees the payload.

**How to know it's fixed:** the `201610` post either succeeds, or its conflict names the category
option and the window.

**Verifier:** none yet.

---

### 125. A top-level `dataSet` key on a `/api/dataValueSets` payload makes every later import answer `409 E7644` with the period rendered as null, and a freshly created data set is invisible to the open-periods check for about two minutes

Two ways to get the same misleading refusal out of the aggregate import. First,
a payload that carries a top-level `"dataSet"` alongside per-value
`dataElement` / `period` / `orgUnit` imports once and then refuses every later
write to the same tuple with `E7644`, whose conflict renders the period as null
even though the request carried one. Second, a data set created moments
earlier is not yet visible to the open-periods check, so a write that just
succeeded fails on its first update and succeeds again about two minutes later,
or immediately after a cache clear.

**Observed on:** `dhis2/core:2.42.6.0` (rev `dd8bdbb`), local stack. The null-period rendering also
appears on `dhis2/core:2.41.10.0` (rev `1a3484f`), where the same conflict reads "Period: `null` is
after latest open future period: `202706` for data element: `dU0GquGkGQr` and data set:
`BfMAe6Itzgt`" for a request that named a period.

**Status (2026-09-11):** new, from the v42 config batch, which lost a cycle's result to both traps before naming them. Observed on `2.42.6`; the null-period rendering also reproduces on `2.41.10`. Not probed on `2.43.1`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. No `E7644` appears: a data set created seconds earlier takes a write and an update (200, no cache clear), and a top-level `dataSet` key updates with 200 repeatedly. An out-of-window period for a non-superuser is refused `409 E8030 "Untimely data entry for data set W44FDs00001 and period(s): [202712]"`, which names the period. The superuser admin is not period-checked at all (#139).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL. (a) A top-level `dataSet` key on a data set more than five minutes old updates with 200 three times running, so that half does not reproduce. (b) A data set created by `/api/metadata` takes a first write with 200 and then refuses every write, updates and first writes of other periods alike, with ``409 E7644 "Period: `202608` does not conform to the open periods of associated data sets"`` for about 20 seconds (timed on `W42CDs00010`), then accepts with no cache clear; the window is shorter than the two minutes the title states, and the conflict quotes the period rather than `null`. One fresh data set (`W42CDs00007`, created in a larger batch) did not show the window at all.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE (2.43.1 was never probed; absent on 2.43.2, matching 2.44). A payload with a top-level `dataSet` key updates the same tuple three times at `200 {updated:1}`, and a data set created by `POST /api/metadata` in the same second takes a write and two updates at 200 with no cache clear; no `E7644` appears anywhere, and an admin far-future period answers 200 (#139) rather than a period-null conflict.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'

# (a) the top-level dataSet key
curl -s -u $A -H "$H" -X POST "$U/api/dataValueSets" -d '{
  "dataSet":"W4dGds00021",
  "dataValues":[{"dataElement":"W4dGde00021","period":"202608","orgUnit":"ImspTQPwCqd","value":"10"}]}'
# -> 200 imported: 1
# repeat with "value":"11":
# -> 409 E7644  "Period: `null` does not conform to the open periods of associated data sets"
#    — the payload carried "period":"202608"
# the same update without the top-level "dataSet" key:
# -> 200 updated: 1

# (b) a data set younger than the cache
# create a data element + a Monthly data set, then immediately:
#   write  -> 200 imported: 1
#   update -> 409 E7644  "Period: `null` does not conform to the open periods of associated data sets"
#   wait ~2 minutes, or:
curl -s -u $A -X POST "$U/api/maintenance?cacheClear=true"      # -> 204
#   update -> 200 updated: 1
```

**Expected:** the conflict names the period the request carried, and a data set is visible to the
open-periods check as soon as it is readable through `/api/dataSets`.

**Actual:** a conflict whose period reads `null`, on a request that named a period; and a window of roughly two minutes
in which a freshly created data set exists for reads and does not exist for the period check.

**Impact:** the message sends a caller looking for a missing `period` field that is present. The
staleness window breaks any script that creates a data set and writes to it in the same run — the
first write lands and the first correction does not, which reads as a data-dependent bug rather
than a cache.

**Workaround in this repo:** probe scripts that create a fixture data set call
`POST /api/maintenance?cacheClear=true` between creating it and writing to it, and omit the
top-level `dataSet` key from `/api/dataValueSets` payloads, naming the data set on each value
instead.

**How to know it's fixed:** the `E7644` conflict quotes the period from the request, and a data set
created a second earlier is accepted by the open-periods check without a cache clear.

---

### 139. A superuser is exempt from the open-future-periods check on `/api/dataValueSets`

**Observed on:** `2.43.1` rev `9cbfbf3` (local stack from the seeded v43 dump) and `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01. On 2.43.1 a non-superuser with data-entry rights is refused
the same periods with `409 E8030`, so the period check works and the superuser skips it. The
2026-09-11 note on #6 that recorded `2.43.1` refusing admin with `E8023` was the attribute-option-combo
check (#41), not the period window. `2.41.10` and `2.42.6` refused admin with `E7644` (#125).

**Status (2026-10-01):** new. 2.44-only as far as the recorded 2.41 to 2.43 evidence reaches.

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** NEW. On a Monthly data set with `openFuturePeriods: 0`, admin writes `209912`, `202612` and `202611` with `200` and they are stored, while a non-superuser with data-entry rights on the same data set and organisation unit is refused ``409 E8030 "Untimely data entry for data set W43SDsFut01 and period(s): `[209912]`"`` (same for 202612 and 202611) and accepted for past `202609`. The `E8023` that #6 recorded for admin on 2.43.1 is the attribute-option-combo check (#41), not the period window.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. On a Monthly data set with `openFuturePeriods: 0`, admin writes `209912`, `202612` and `202611` with 200 and they are stored, while a non-superuser with data-entry rights on the same data set and organisation unit is refused ``409 E8030 "Untimely data entry for data set W43PDsFut01 and period(s): `[209912]`"`` (same for `202612`) and accepted for `202609`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE. On `W42CDs00001` (Monthly, `openFuturePeriods: 0`), admin is refused `209912` and `202612` with ``409 E7641 "Period: `209912` is after latest open future period: `202609` ..."``, the same code a non-superuser with data-entry rights (`w42cuser`) receives for `209912`, `202612` and `202611`; the non-superuser is accepted for `202609`. Nothing is stored for admin.

**Repro:**

```bash
# A Monthly data set with openFuturePeriods 0 containing <DE>, assigned to <OU>:
curl -s -u admin:district -X POST http://localhost:8080/api/dataValueSets -H 'Content-Type: application/json' \
  -d '{"dataValues":[{"dataElement":"<DE>","period":"209912","orgUnit":"<OU>","value":"77"}]}'
# 200, and the value is stored

# The same kind of row as a user without ALL, for a period outside the window:
# 409 E8030 "Untimely data entry for data set <DS> and period(s): [<period>]"
```

**Expected:** the data set's future-period window applies to every user, or the release documents
the exemption as a superuser privilege.

**Actual:** admin writes arbitrarily far-future values; only users without `ALL` are refused.

**Impact:** a test or script that checks period windows as admin passes on 2.44 and fails for real
users. The far-future half of #6's repro no longer fires for admin on 2.44.

**Workaround in this repo:** none; period-window checks have to run as a user without `ALL`.

**How to know it's fixed:** the admin post above answers `409` with the same code a user without
`ALL` receives.

---

## Data set completeness registration

**Summary.** Completeness registration does not follow the data it registers. On 2.41 and 2.42 a `dryRun=true` import persists the registration and a registration is written even when every value is refused; on 2.43 and 2.44 the first registration for a never-used period fails with an opaque `Failed to flush BatchHandler` and the identical retry succeeds. A client cannot treat a registration as evidence that the data arrived.

**Versions affected:** 2.41.10 (2 of 3), 2.42.7 (2 of 3), 2.43.2 (1 of 3), 2.44-SNAPSHOT `c48aedc` (1 of 3). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#78](#78-dryruntrue-on-apidatavaluesets-still-persists-the-completeness-registration), [#79](#79-completeness-registers-off-completedate-even-when-every-data-value-is-refused), [#81](#81-first-completeness-registration-for-a-never-persisted-period-fails-with-an-opaque-failed-to-flush-batchhandler-the-identical-retry-succeeds).

### 78. `dryRun=true` on `/api/dataValueSets` still persists the completeness registration

A dry-run data value set import carrying `completeDate` writes no values - and stores
the complete-data-set registration anyway. The one thing a dry run promises is that
nothing persists.

**Observed on:** DHIS2 2.42.6-SNAPSHOT rev `9f44cd4` (play dev-2-42, 2026-08-12). NOT
reproducible on 2.43.1 rev `9cbfbf3`, which persists nothing under `dryRun=true`.

**Status per major (local stacks, 2026-09-07):** STILL on the released `2.42.6.0` (the dry run stores the registration and persists no value); not present on `2.43.1.0`, as the entry says.

**Status (2026-09-11):** STILL on `2.41.10` and `2.42.6`, absent on `2.43.1` — the 2.42-only scope does not hold. On `2.41.10` `POST /api/dataValueSets?dryRun=true` carrying `completeDate:"2020-05-05"` answers `409 WARNING {ignored:1}` `E7641`, persists no data value, and `GET /api/completeDataSetRegistrations` then returns `"date":"2020-05-05","storedBy":"admin","completed":true`, exactly as `2.42.6` does. `2.43.1` persists nothing.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED, as on 2.43.1. `POST /api/dataValueSets?dryRun=true` carrying `completeDate: "2020-05-05"` answers 200 and persists nothing: `GET /api/completeDataSetRegistrations` stays `{}` and the data value answers 404.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. `POST /api/dataValueSets?dryRun=true` carrying `completeDate:"2020-05-05"` for the future period `204207` answers `409 WARNING`, `ignored:1`, conflict `E7641` (worded "Period: `null` is after latest open future period: `202707`"), persists no value, and `GET /api/completeDataSetRegistrations` then returns `"date":"2020-05-05","storedBy":"admin","completed":true`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, as on 2.43.1. `POST /api/dataValueSets?dryRun=true` carrying `completeDate:"2020-05-05"` stores no registration either way: with an accepted value at `204307` it answers `200 OK` (`updated:1`, `dataSetComplete:"2020-05-05"`) and with a refused value at `204306` `409 ERROR` `E8122` (`dataSetComplete:"false"`); `GET /api/completeDataSetRegistrations` stays `{}` and the data value answers 404 for both. The future-period lever does not fire for admin on 2.43 (#139), so the refusal was provoked with a non-numeric value.

**Repro:**

```bash
B=https://play.im.dhis2.org/dev-2-42; A=admin:district
curl -s -u $A -H Accept:application/json \
  "$B/api/completeDataSetRegistrations?dataSet=BfMAe6Itzgt&period=204001&orgUnit=y77LiPqLMoq"   # {}
echo '{"dataSet":"BfMAe6Itzgt","period":"204001","orgUnit":"y77LiPqLMoq","completeDate":"2020-05-05",
       "dataValues":[{"dataElement":"dU0GquGkGQr","categoryOptionCombo":"V6L425pT3A0","value":"9"}]}' \
 | curl -s -u $A -H Accept:application/json -H Content-Type:application/json -X POST --data-binary @- \
   "$B/api/dataValueSets?dryRun=true"
curl -s -u $A -H Accept:application/json \
  "$B/api/completeDataSetRegistrations?dataSet=BfMAe6Itzgt&period=204001&orgUnit=y77LiPqLMoq"
```

**Expected:** still `{}` - a dry run persists nothing.

**Actual:** a stored registration.

**Workaround in the dhis2w-fhir pack:** the forwarder never sends `completeDate` on a data value
set - the completeness claim is a separate `POST /api/completeDataSetRegistrations`
made only after a real import succeeds (`translate_aggregate_response` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/conversion/payloads.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/conversion/payloads.py); `_register_completeness`
in [`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py)).

**Verifier:** none yet.

---

### 79. Completeness registers off `completeDate` even when every data value is refused

The same import without `dryRun`: every value refused (`importCount
{imported: 0, updated: 0, ignored: 1}`, HTTP 409, conflict `E7641`) - and the tuple is
registered `completed: true` anyway. A completeness claim about data the import
refused is a statement nothing supports.

**Observed on:** DHIS2 2.42.6-SNAPSHOT rev `9f44cd4` (2026-08-12). 2.43.1 rev
`9cbfbf3` answers `dataSetComplete: "false"` and registers nothing - sound.

**Status per major (local stacks, 2026-09-07):** STILL on the released `2.42.6.0` (the registration is stored while every value is refused with `E7641`); not present on `2.43.1.0`.

**Status (2026-09-11):** STILL on `2.41.10` and `2.42.6`, absent on `2.43.1` — the 2.42-only scope does not hold. On `2.41.10`, virgin period `204011`: `409`, `status: WARNING`, `importCount {imported:0,updated:0,ignored:1}`, conflict `E7641`, and the registration is stored `completed:true`. `2.43.1` answers `dataSetComplete: "false"` and stores nothing.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED, as on 2.43.1. With every value refused (`409 ERROR`, `E8122`, `ignored: 1`), the response carries `dataSetComplete: "false"` and no registration is stored.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. The same import without `dryRun` on the virgin period `204208` answers `409 WARNING`, `importCount {imported:0,updated:0,ignored:1}`, conflict `E7641`, with `dataSetComplete:"2020-05-05"` in the summary, and the registration is stored `completed:true`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, as on 2.43.1. The import without `dryRun` on the virgin period `204308`, its only value non-numeric, answers `409 ERROR`, `importCount {imported:0,updated:0,ignored:1}`, conflict `E8122`, `dataSetComplete:"false"`, and no registration is stored.

**Repro:** the entry-78 repro without `dryRun=true`, against a payload whose value the
instance refuses.

**Expected:** no registration when the values were refused, as 2.43 behaves.

**Actual (2.42):** HTTP 409 with the conflict, and the registration stored.

**Workaround in the dhis2w-fhir pack:** same as entry 78 - `completeDate` is never sent; the
separate completeness call fires only after the import report says the values landed.

**Verifier:** none yet.

---

### 81. First completeness registration for a never-persisted period fails with an opaque `Failed to flush BatchHandler`; the identical retry succeeds

**Observed on:** DHIS2 2.43.1 rev `9cbfbf3` (local stack, 2026-08-12). Not
reproducible on 2.42.6-SNAPSHOT. Measured 12/20 failures on fresh periods versus 0/8
on periods a data value had already touched.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL and sharper: ten never-persisted periods (`203501` to `203510`) all failed on the first attempt with `409 "Failed to flush BatchHandler"`, and every retried one succeeded; on this build the first attempt on a virgin period looks deterministic rather than intermittent.

**Status (2026-09-11):** v43-only, and the 2026-09-07 sharpening to "deterministic" does not survive. On `2.43.1` 20 of 20 virgin periods `209101`-`209208` failed on the first post with `409 description: "The import process failed: Failed to flush BatchHandler"` and succeeded on the byte-identical retry — yet ten periods `204501`-`204510` succeeded first try in the same session, so the entry's original intermittency reading fits better. On `2.41.10` ten never-persisted periods `204101`-`204110` each registered on the **first** post with no `Failed to flush BatchHandler` at all.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. All 10 never-persisted periods `204601`-`204610` failed their first POST with `409 description: "The import process failed: Failed to flush BatchHandler"` and all counts zero, and the byte-identical retry answered 200 every time.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. All ten never-used periods `199301` to `199310` failed their first POST with `409 description: "The import process failed: Failed to flush BatchHandler"`, all counts zero and no conflicts; the byte-identical retry answered `200 imported: 1` every time.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. All ten never-persisted periods `203601`-`203610` failed their first POST with `409 description: "The import process failed: Failed to flush BatchHandler"`, and every byte-identical retry answered 200.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. Ten never-persisted periods `196201`-`196210` (Child Health at Gbenikoro MCHP) each registered on the first POST (`200`, `imported: 1`), with no `Failed to flush BatchHandler`.

**Repro:**

```bash
B=http://localhost:8080; A=admin:district
BODY='{"completeDataSetRegistrations":[{"dataSet":"BfMAe6Itzgt","period":"203401",
       "organisationUnit":"y77LiPqLMoq","completed":true}]}'
echo "$BODY" | curl -s -u $A -H Accept:application/json -H Content-Type:application/json \
  -X POST --data-binary @- "$B/api/completeDataSetRegistrations"   # 409
echo "$BODY" | curl -s -u $A -H Accept:application/json -H Content-Type:application/json \
  -X POST --data-binary @- "$B/api/completeDataSetRegistrations"   # 200
```

**Expected:** the first attempt registers, or fails with a conflict naming a cause.

**Actual:** 409 carrying `description: "The import process failed: Failed to flush
BatchHandler"`, empty `conflicts`, all counts zero - indistinguishable from a real
refusal; the byte-identical retry succeeds because the first attempt created the
period row as a side effect.

**Workaround in the dhis2w-fhir pack:** none needed in practice - the forwarder posts the data
values first, which persists the period properly, so the completeness call never sees
a virgin period.

**Verifier:** none yet.

---

## Analytics

**Summary.** `/api/analytics/rawData` and `/api/analytics/dataValueSet` answer a Tomcat 404 unless the URL carries a `.json` suffix, whatever the `Accept` header, and on 2.43 and 2.44 the analytics table build aborts in the event stage with `column "yearly" does not exist` for an event program with data. A client that negotiates content the standard way gets an HTML 404, and an instance with event data has no current analytics.

**Versions affected:** 2.41.10 (1 of 2), 2.42.7 (1 of 2), 2.43.2 (2 of 2), 2.44-SNAPSHOT `c48aedc` (2 of 2). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#1](#1-apianalyticsrawdata-and-apianalyticsdatavalueset-require-the-json-url-suffix), [#36](#36-v43-building-event-analytics-for-an-event-program-with-2024-data-fails-with-column-yearly-does-not-exist).

### 1. `/api/analytics/rawData` and `/api/analytics/dataValueSet` require the `.json` URL suffix

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, build revision `eaf4b70`, build time `2026-01-30`).

**Status per major (local stacks and all six play channels, 2026-09-07):** STILL: `/api/analytics/rawData` and `/api/analytics/dataValueSet` without the `.json` suffix answer a Tomcat 404 HTML page whatever the `Accept` header, while `/api/analytics` honours the header.

**Status (2026-09-11):** STILL on `2.41.10`, `2.42.6` and `2.43.1`: `/api/analytics/rawData` and `/api/analytics/dataValueSet` without the `.json` suffix answer a Tomcat `404 text/html` whatever the `Accept` header, and 200 with it, on every major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `/api/analytics/rawData` and `/api/analytics/dataValueSet` without the `.json` suffix answer a Tomcat `404 text/html` with `Accept: application/json`, and 200 `application/json` with it, locally and on play `dev`; `/api/analytics` honours the header.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `/api/analytics/rawData` and `/api/analytics/dataValueSet` without the `.json` suffix answer a Tomcat `404 text/html` with `Accept: application/json` (and without it), and 200 `application/json` with the suffix, locally and on play `stable-2-42-7`; `/api/analytics` honours the header.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `/api/analytics/rawData` and `/api/analytics/dataValueSet` without the `.json` suffix answer a Tomcat `404 text/html` with `Accept: application/json` (and without it), and 200 `application/json` with the suffix, locally and on play `2.43` (2.43.2); `/api/analytics` honours the header.

**Repro (against any v42 instance):**

```bash
# Parent resource — content negotiation works, extension not required:
curl -s -u admin:district -H 'Accept: application/json' \
  'http://localhost:8080/api/analytics?dimension=dx:DEancVisit1&dimension=pe:LAST_12_MONTHS&dimension=ou:NORNorway01' \
  -o /dev/null -w '%{http_code}  %{content_type}\n'
# 200  application/json;charset=UTF-8

# Sub-resource rawData — Accept header ignored:
curl -s -u admin:district -H 'Accept: application/json' \
  'http://localhost:8080/api/analytics/rawData?dimension=dx:DEancVisit1&dimension=pe:LAST_12_MONTHS&dimension=ou:NORNorway01' \
  -o /dev/null -w '%{http_code}  %{content_type}\n'
# 404  text/html;charset=utf-8     <-- Tomcat "no static resource" page

# Add .json and it works:
curl -s -u admin:district \
  'http://localhost:8080/api/analytics/rawData.json?dimension=dx:DEancVisit1&dimension=pe:LAST_12_MONTHS&dimension=ou:NORNorway01' \
  -o /dev/null -w '%{http_code}  %{content_type}\n'
# 200  application/json;charset=UTF-8

# Same on dataValueSet:
curl -s -u admin:district -H 'Accept: application/json' \
  'http://localhost:8080/api/analytics/dataValueSet?dimension=dx:...' \
  -o /dev/null -w '%{http_code}\n'
# 404
```

**Expected:** Accept-based content negotiation on every `/api/analytics/*`
sub-resource, matching the parent endpoint. Alternatively, if the explicit
extension is intentional, the mapping should at least 406 with a clear
message — not 404 — so callers know the route exists but the representation
doesn't.

**Actual:** Silent 404 that looks like "endpoint doesn't exist", when really
it's "endpoint exists but MVC mapping only accepts extension-suffixed paths".
Almost certainly a `@RequestMapping` / `ResourceHandler` mismatch in DHIS2's
`AnalyticsController` — the sub-path mappings appear to be registered with
`.json` / `.xml` only, whereas `/api/analytics` has a catch-all registered
that does content negotiation.

**Impact:** Any HTTP client doing the standards-compliant thing (send
`Accept: application/json`, no URL extension) silently fails. Painful to
debug because the error body is Tomcat's 404 page, not a JSON error from
DHIS2.

**Workaround in this repo:** Hardcode `.json` in the service-layer URLs —
`packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/analytics/service.py`.
Revisit and remove when DHIS2 fixes the mapping.

**How to know it's fixed:** the first `curl` above (with `Accept:
application/json`, no extension) returns `200 application/json`.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_1_live_verifier`

---

### 36. v43: building event analytics for an event-program with 2024 data fails with `column "yearly" does not exist`

**STATUS:** STILL PRESENT (workaround active in `infra/compose.yml` analytics-trigger sidecar via `skipPrograms=lxAQ7Zs9VYR`). Live verifier `test_bug_36_live_verifier` is skipped — reproducing requires a full analytics rebuild against seeded 2024 event data, which is too slow + side-effect-heavy for the regression-suite shape. No client-side fix possible — bug is in DHIS2's analytics table builder.

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:2.43.0.0` from Docker Hub, `make dhis2-run DHIS2_VERSION=v43`). Login as `admin/district`. Triggered by running `POST /api/resourceTables/analytics` against the seeded play stack with at least one event-program-with-2024-data (`lxAQ7Zs9VYR` Antenatal Care in the Sierra Leone fixture).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: the server log carries `ERROR: column "yearly" does not exist`, `lastAnalyticsTableSuccess` stays at `1970-01-01`, the aggregate query for a seeded data element answers zero rows and the event analytics query answers `409 42P01 "a referenced table does not exist"`, while the `analytics-trigger` sidecar prints "Analytics tables completed successfully" because it reads the job's own notification rather than the table state.

**Status (2026-09-11):** v43-only, confirmed: the `2.42.6` and `2.41.10` analytics builds are healthy (`lastAnalyticsTableSuccess` current on both, event analytics 200, zero `yearly` lines in the v41 log).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, the identical statement. `POST /api/resourceTables/analytics` aborts after 9 s on `bad SQL grammar [create unlogged table "analytics_event_lxaq7zs9vyr_2024_temp" (check(yearly = '2024')) inherits ("analytics_event_lxaq7zs9vyr_temp");]` / `ERROR: column "yearly" does not exist`. The partition is logged with `columns: '0'`, `lastAnalyticsTableSuccess` stays `1970-01-01`, and the event query answers `409 E7144 42P01`. The `column ax.monthly does not exist` that aggregate analytics then reports is downstream of this: the job aborts in the event stage before the data value stage, so the aggregate `analytics_2025` table left in the database (42 columns, `year` and `pe` but no `monthly` or `yearly`) is never rebuilt, and 2.44's aggregate SQL selects `ax."monthly"` from it.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL for the event stage. `POST /api/resourceTables/analytics` fails in about 8 s on ``bad SQL grammar [create unlogged table "analytics_event_lxaq7zs9vyr_2024_temp" (check(yearly = '2024')) inherits ("analytics_event_lxaq7zs9vyr_temp");]``, which `/api/scheduling/completed/ANALYTICS_TABLE` places in the stage "Creating analytics tables: 'EVENT'"; `lastAnalyticsTableSuccess` stays `1970-01-01` and the event query answers `409 E7144 42P01`. The job now runs EVENT after DATA_VALUE, COMPLETENESS_TARGET, ORG_UNIT_TARGET and OWNERSHIP, so the aggregate tables are built and swapped before the abort. Even so, `/api/analytics?dimension=dx:s46m5MS0hxu&dimension=pe:202503&dimension=ou:ImspTQPwCqd&skipCache=true` answers `200` with `rows: []` while `/api/analytics/rawData.json` for the same dimensions returns 296 rows (held without an entry until it is seen after a successful analytics run).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. A full `POST /api/resourceTables/analytics` on the restored seed aborts in the event stage: `create unlogged table "analytics_event_iphinat79uw_2025_temp" (check(yearly = '2025'))` fails with `ERROR: column "yearly" does not exist`, and the job's last notification is `ERROR "processing aborted: skipped stage, failing item caused abort. 0 successful and 1 failed items"`. The failing table is now the Child Programme's event table rather than Antenatal Care's.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only as on 2.42.6. A full analytics run (job `x6LoVrxcolV`, no `lastYears`) finished `SUCCESS` with the EVENT stage populating `analytics_event_iphinat79uw_2025`, `lxaq7zs9vyr_2026`, `pranccare01_2025` and `evtsupvis01_2025` partitions; `lastAnalyticsTableSuccess` is current and `/api/analytics/events/aggregate/IpHINAT79UW` answers 200 with rows.

**Repro (against any v43 instance with seeded event data):**

```bash
# Trigger a full analytics rebuild against a stack that has aggregate
# data for 2024 and at least one without-registration event program.
TASK=$(curl -sf -u admin:district -X POST 'http://localhost:8080/api/resourceTables/analytics' \
  | python3 -c "import json,sys; print(json.load(sys.stdin)['response']['id'])")

# Poll the task — the build aborts within seconds with a SQL grammar error
# trying to create the year-partitioned event analytics temp table:
curl -sf -u admin:district "http://localhost:8080/api/system/tasks/ANALYTICS_TABLE/$TASK" \
  | python3 -m json.tool | grep -A 1 '"level":"ERROR"'
# "level": "ERROR",
# "message": "StatementCallback; bad SQL grammar
#             [create unlogged table \"analytics_event_lxaq7zs9vyr_2024_temp\"
#                  (check(yearly = '2024')) inherits (\"analytics_event_lxaq7zs9vyr_temp\");]
#             ERROR: column \"yearly\" does not exist"
```

**Expected:** Either the year-partitioned event analytics table builds successfully (matching v42's behaviour) or the build skips that partition gracefully when the inherited parent table doesn't carry a `yearly` column.

**Actual:** v43's `AbstractJdbcTableManager` emits a `CHECK(yearly = '<year>')` constraint when creating year-partition `analytics_event_<program>_<year>_temp` tables, but the parent `analytics_event_<program>_temp` table doesn't have a `yearly` column. The Postgres planner rejects the constraint, the whole `ANALYTICS_TABLE` job aborts after the first such failure, and any subsequent / parallel analytics queries fail because the resource-table swap never happens. Aggregate analytics partitions (`analytics`, `analytics_<year>`) are also left unbuilt because the job didn't reach the swap stage.

The compose-time analytics-trigger sidecar (which runs once just after DHIS2 boots, before any aggregate data is seeded) doesn't trigger the bug — there's no 2024 event data yet so the year-partition isn't created. The bug surfaces on the *post-seed* rebuild called by `infra/scripts/build_e2e_dump.py::run_analytics()` (and any subsequent `d2w maintenance refresh analytics`).

**Impact:** Any v43 stack that imports event data for one or more event programs and then runs an analytics rebuild. Affects: this repo's `make refresh-and-verify DHIS2_VERSION=v43` flow (the post-seed rebuild hangs / fails), and any production v43 deployment with event programs and a periodic analytics refresh.

**Workaround in this repo:** `infra/compose.yml`'s analytics-trigger entrypoint posts to `POST /api/resourceTables/analytics?skipPrograms=lxAQ7Zs9VYR`. **This is insufficient (re-verified 2026-06-09 on `2.43.0.0` + `2.43.1-SNAPSHOT`):** v43 ignores `skipPrograms` (the job runs with `skipPrograms: []`), and even if honoured the `yearly` error *also* fires on Child Programme `iphinat79uw` (2025 partition) — so the analytics job aborts regardless and `lastAnalyticsTableSuccess` stays epoch-`1970` on a fresh v43 stack (aggregate analytics never swaps in either, because the job aborts first). The earlier note that "other programs build normally" was wrong. See `infra/compose.yml`.

**How to know it's fixed:** `POST /api/resourceTables/analytics` against a v43 stack with seeded 2024 event data for `lxAQ7Zs9VYR` runs to completion without `bad SQL grammar` / `column "yearly" does not exist` in the task log.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_36_live_verifier`

---

## Predictors and expressions

**Summary.** The predictor engine and the expression service disagree, and the engine fails quietly. `/api/expressions/description` parses no aggregator spelling the predictor engine runs, predictors whose generator reads data generate nothing on 2.43 and 2.44, and running a predictor UID that does not exist answers 500 with a NullPointerException message. A client cannot validate a predictor before running it, and a run that produces nothing reports success.

**Versions affected:** 2.41.10 (1 of 4), 2.42.7 (3 of 4), 2.43.2 (3 of 4), 2.44-SNAPSHOT `c48aedc` (3 of 4). Not retested or inconclusive: 3 on 2.41.10, 1 on 2.43.2, 1 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#31](#31-apiexpressionsdescription-parses-no-aggregator-spelling-in-predictor_generator-context-while-the-predictor-engine-runs-the-expressions-it-refuses), [#141](#141-post-apipredictorsuidrun-with-a-uid-that-does-not-exist-answers-500-with-a-nullpointerexception-message), [#142](#142-predictors-whose-generator-reads-data-produce-no-predictions), [#151](#151-post-apipredictorsrunpredictoruid-ignores-the-filter-and-runs-every-predictor).

### 31. `/api/expressions/description` parses no aggregator spelling in `PREDICTOR_GENERATOR` context, while the predictor engine runs the expressions it refuses

The description endpoint is the only surface a caller has for validating a
predictor generator before saving it, and in `PREDICTOR_GENERATOR` context it
refuses every aggregator spelling — `avg`, `AVG`, `sum`, `SUM` alike — with one
generic message. A bare operand validates, so the endpoint is reachable and the
operand syntax is understood; only the aggregator call is not. Predictors
carrying exactly the refused expressions run and produce values.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks, and all six play channels.

**Status on every current release (2026-09-07):** the premise no longer holds anywhere. On
`2.41.9.1`, `2.42.6.0` and `2.43.1.0` (local stacks) and on all six play channels,
`GET /api/expressions/description?context=PREDICTOR_GENERATOR&expression=...` answers
`{"status":"ERROR","message":"Expression is not well-formed"}` for `avg()`, `AVG()`, `sum()`,
`SUM()` and every other aggregator in either case, while the bare operand
`#{s46m5MS0hxu.Prlt0C1RF0s}` validates.

**Status (2026-09-11):** INVERTED on all three, which is why the entry above describes the refusal rather than the uppercase-only premise it was filed on. `2.41.10`, `2.42.6` and `2.43.1` each answer `{"status":"ERROR","message":"Expression is not well-formed"}` to all four spellings while the bare operand answers `{"status":"OK","description":"BCG doses given Fixed, <1y"}`, and the seeded lowercase predictors run on every major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** PARTIAL. The refusal holds: `avg`, `AVG`, `sum` and `SUM` answer `{"status":"ERROR","message":"Expression is not well-formed"}` (HTTP 200), the bare operand answers `{"status":"OK","message":"Valid",...}`, and POST answers 405. The engine half could not be confirmed, because on 2.44 no generator that reads data produces a prediction at all (#142).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL, unchanged from rev `b732899`. The engine half was not run: a predictor run writes into seeded periods, and #142 still blocks it.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL. The refusal holds: `GET /api/expressions/description?context=PREDICTOR_GENERATOR` answers `{"status":"ERROR","message":"Expression is not well-formed"}` to `avg`, `AVG`, `sum` and `SUM` while the bare operand answers `{"status":"OK","message":"Valid",...}`, and POST is 405. The cause is that the endpoint does not bind `context` at all: the OpenAPI document declares only `expression`, and `context=BOGUS` answers the same as `PREDICTOR_GENERATOR`, so every context gets the same non-predictor grammar. The per-object `POST /api/predictors/expression/description` (text/plain body) validates lowercase `avg(...)` and `sum(...)` (`"description":"avg(BCG doses given Fixed, <1y)"`) and refuses `AVG`/`SUM`, locally and on play `stable-2-42-7`, so a generator can be validated, through the predictor endpoint rather than the one the entry names; there an unknown data element UID draws the same generic "Expression is not well-formed" as a syntax error. The engine half holds: purpose-built lowercase predictors run (#142). Impact and Workaround below now name the predictor endpoint.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** PARTIAL. The refusal holds: `GET /api/expressions/description?context=PREDICTOR_GENERATOR` answers `{"status":"ERROR","message":"Expression is not well-formed"}` (HTTP 200) to `avg`, `AVG`, `sum` and `SUM`, the bare operand answers `{"status":"OK","message":"Valid",...}`, and POST is 405, locally and on play 2.43.2. As on 2.42.7, the endpoint does not bind `context` (the OpenAPI document declares only `expression`, and `context=BOGUS` validates the bare operand), while `POST /api/predictors/expression/description` validates lowercase `avg(...)` and `sum(...)` and refuses `AVG`/`SUM`. The engine half cannot be shown on v43: purpose-built predictors `#{W43KDeSrc01}+100` and `avg(#{W43KDeSrc01})` over values 10/20/30/39 written for the check answer `Generated 0 predictions` (#142).

**Repro (any instance with a data element / category option combo pair):**

```bash
U=http://localhost:8080
for e in 'avg(#{s46m5MS0hxu.Prlt0C1RF0s})' 'AVG(#{s46m5MS0hxu.Prlt0C1RF0s})' \
         'sum(#{s46m5MS0hxu.Prlt0C1RF0s})' 'SUM(#{s46m5MS0hxu.Prlt0C1RF0s})'; do
  curl -s -u admin:district -G "$U/api/expressions/description" \
    --data-urlencode 'context=PREDICTOR_GENERATOR' --data-urlencode "expression=$e" | jq -c .
done
# -> {"status":"ERROR","message":"Expression is not well-formed"}   x4

# The bare operand, same context:
curl -s -u admin:district -G "$U/api/expressions/description" \
  --data-urlencode 'context=PREDICTOR_GENERATOR' \
  --data-urlencode 'expression=#{s46m5MS0hxu.Prlt0C1RF0s}' | jq -c .
# -> {"status":"OK","description":"BCG doses given Fixed, <1y"}

# And the predictor that carries the refused expression runs:
curl -s -u admin:district "$U/api/predictors/PrdAvgBCG01?fields=generator[expression]"
# -> {"generator":{"expression":"avg(#{s46m5MS0hxu.Prlt0C1RF0s})"}}
```

`POST /api/expressions/description` answers `405` on `2.41.10` and `2.42.6`, so the `GET` form is
the only channel.

**Expected:** the endpoint accepts the expressions the predictor engine executes, in whichever case
the language defines, so a caller can validate a generator before saving it. Failing that, a
message that names what it could not parse.

**Actual:** every aggregator spelling is refused with `{"status":"ERROR","message":"Expression is
not well-formed"}`, which names nothing, while the same expression stored on a predictor runs. The
validation surface and the execution surface disagree about the language.

**Impact:** a caller cannot validate a predictor generator through `/api/expressions/description`,
which ignores `context`. Any authoring path that checks the expression there before writing it,
the obvious defensive move, rejects expressions that work. The per-object
`POST /api/predictors/expression/description` (and its `skipTest`, `validationRules` and
`indicators` siblings) does validate, in lowercase only, so the working validator is one a caller
has to know about.

**Workaround in this repo:** `infra/scripts/seed/workspace_fixtures.py` writes the seeded
`PrdAvgBCG01` / `PrdSumBCG01` generators in lowercase and does not validate them through
`/api/expressions/description`, which validates none of them. The in-file comment pins the case
choice.

**How to know it's fixed:** `context=PREDICTOR_GENERATOR` with `avg(#{DE.COC})` answers
`{"status":"OK", ...}`, and the case question can be asked again afterwards.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_31_live_verifier`

---

### 141. `POST /api/predictors/{uid}/run` with a UID that does not exist answers 500 with a NullPointerException message

**Observed on:** `2.43.1` rev `9cbfbf3` (local stack from the seeded v43 dump) and `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01. Both stacks run the Glowroot agent, whose name appears in the
message. 2.42.6 unverified (the endpoint is a POST, and play is not written to).

**Status (2026-10-01):** new. Seen on 2.44 only so far; 2.43.1 and 2.42.6 unverified.

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** NEW. `POST /api/predictors/W43SPd00001/run?startDate=2026-09-01&endDate=2026-09-30` with an absent UID answers `500` `Cannot invoke "org.hisp.dhis.predictor.Predictor.getName()" because "glowroot$enabled$0" is null`, word for word as on 2.44 (the local 2.43.1 image also runs the Glowroot agent).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `POST /api/predictors/W43PPd00001/run?startDate=2026-09-01&endDate=2026-09-30` for an absent UID answers `500` `Cannot invoke "org.hisp.dhis.predictor.Predictor.getName()" because "glowroot$enabled$0" is null`, word for word (the local image runs the Glowroot agent).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, the first confirmation on v42. `POST /api/predictors/W42KPd00001/run?startDate=2026-09-01&endDate=2026-09-30` for an absent UID answers `500` `Cannot invoke "org.hisp.dhis.predictor.Predictor.getName()" because "glowroot$enabled$0" is null`, word for word as on 2.43 (the local image runs the Glowroot agent), while `GET /api/predictors/W42KPd00001` answers `404 E1005`. The scheduled path fails the other way: a `PREDICTOR` job configuration whose `predictors` list names an absent UID completes `SUCCESS` with `predictors=0` rather than failing.

**Repro:**

```bash
curl -s -u admin:district -X POST \
  'http://localhost:8080/api/predictors/W44FPd00001/run?startDate=2026-09-01&endDate=2026-09-30'
# 500 "Cannot invoke \"org.hisp.dhis.predictor.Predictor.getName()\" because \"glowroot$enabled$0\" is null"
```

**Expected:** `404 E1005` naming the predictor UID.

**Actual:** a 500 whose message is a NullPointerException. The variable it names comes from the
Glowroot instrumentation in the local image, so an instance without the agent may word it
differently; the null predictor behind it is DHIS2's.

**Impact:** a predictor run with a mistyped UID reads as a server crash rather than a missing
object.

**Workaround in this repo:** none.

**How to know it's fixed:** the post above answers 404.

---

### 142. Predictors whose generator reads data produce no predictions

**Observed on:** `2.43.1` rev `9cbfbf3` (local stack from the seeded v43 dump) and `2.44-SNAPSHOT` rev `b732899` (local stack), 2026-10-01. On 2.43.1 it also holds for values written through the API
moments earlier, so the seed is not the cause. 2.42.6 unverified (running a predictor writes predictions).

**Status (2026-10-01):** new, provisional. Needs one run on play `dev` or a second 2.44 stack before
it is treated as confirmed, and one on 2.43.1 to scope it.

**Status on 2.43.1 (rev 9cbfbf3, local, 2026-10-01):** NEW. The seeded `PrdAvgBCG01` over 2025-06 answers `Generated 0 predictions` although `s46m5MS0hxu.Prlt0C1RF0s` holds 199, 208 and 211 facility values for 202503-202505, and purpose-built predictors with `#{s46m5MS0hxu.Prlt0C1RF0s}+100` and `avg(...)` also generate 0 while a constant `5` generates 1166. With `NEVER_SKIP` the generator `#{s46m5MS0hxu}+100` writes `100.0` at Zimmi CHC, whose 202506 source value is 39, so the data reference evaluates as missing. A predictor over values written through the API for this check (source `39` at Ngelehun CHC, `#{de}+100` with `NEVER_SKIP`) wrote `100.0`, so the data reference reads as missing on fresh data too: the predictor engine, not the seed.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. `PrdAvgBCG01` over 2025-06 answers `Generated 0 predictions`, and `#{s46m5MS0hxu.Prlt0C1RF0s}+100` under `SKIP_IF_ALL_VALUES_MISSING` also generates 0. With `NEVER_SKIP` the same generator writes `100.0` at all 1166 facilities, including `BNFrspDBKel`, whose 202506 source value is 39. The constant generator `5` generates 1166 predictions on this seed.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. The seeded `PrdAvgBCG01` over 2025-06 answers `Generated 0 predictions` although `s46m5MS0hxu` holds 3430 values across 2025-01 to 2025-12. Purpose-built predictors over the facility level for 2025-06: the constant generator `5` generates 1166, `#{s46m5MS0hxu}+100` with `SKIP_IF_ALL_VALUES_MISSING` generates 0, and the same with `NEVER_SKIP` generates 1166 and writes `100.0` at `KiheEgvUZ0i`, which holds 145 for 2025-06, so the data reference still evaluates as missing.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE on v42. Over values written for this check at Gbenikoro MCHP, a predictor `#{W42KDeSrc01}+100` (`SKIP_IF_ALL_VALUES_MISSING`, facility level) answered `Generated 1 predictions` and wrote `139.0` from the source `39`; `avg(#{W42KDeSrc01})` with sequential sample count 3 over source values 10, 20, 30 wrote `20.0`; the constant `5` at the country level wrote `5.0`. The data reference evaluates on 2.42.7. The seeded `PrdAvgBCG01` was not run, to keep predictions out of the seed's output data element.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, seen by the #31 check: purpose-built predictors `#{W43KDeSrc01}+100` and `avg(#{W43KDeSrc01})` over source values 10, 20, 30 and 39 written for the check answer `Generated 0 predictions`.

**Repro:**

```bash
curl -s -u admin:district -X POST \
  'http://localhost:8080/api/predictors/PrdAvgBCG01/run?startDate=2025-06-01&endDate=2025-06-30'
# "Generated 0 predictions"
# although s46m5MS0hxu holds 3430 values across 202501..202512 on the local seed
```

**Expected:** the seeded predictor writes its rolling averages for 2025-06.

**Actual:** 0 predictions. A purpose-built predictor with generator `#{<DE>}+100` (sample count 0)
or `avg(#{<DE>})` (sample count 3) also generates 0, while the same predictor with the constant
generator `5` generates 15.

**Impact:** if confirmed, predictors that read data are silently inert on 2.44: the run answers
success and writes nothing.

**Workaround in this repo:** none.

**How to know it's fixed:** the run above reports a non-zero count and the predicted values read
back.

---

### 151. `POST /api/predictors/run?predictor=<uid>` ignores the filter and runs every predictor

`/api/predictors/run` declares only `startDate` and `endDate`. An undeclared `predictor=` is
dropped without a word, so a caller who means to run one predictor over a range runs all of them.
Running one predictor is `POST /api/predictors/{uid}/run`. The same silent-unknown-parameter pattern
as #98 and #126, on a route that writes data.

**Observed on:** `2.42.7` rev `633b694` (local stack), 2026-10-27. The committed v42 and v43
documents declare only `startDate` and `endDate` on the route. Not run on other releases.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found when the v42 predictor batch ran it by mistake; over 2026-09 every predictor ran and produced `Generated 0 predictions`, so nothing was written.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district
curl -s -u $A -X POST "$U/api/predictors/run?startDate=2026-09-01&endDate=2026-09-30&predictor=<one predictor uid>"
# 200 "Generated <n> predictions", the run-all answer: `predictor=` is not read
curl -s -u admin:district https://play.im.dhis2.org/stable-2-42-7/api/openapi/openapi.json \
  | jq -c '[.paths["/api/predictors/run"].post.parameters[]|.name]'
# ["endDate","startDate"]
```

**Expected:** an undeclared parameter is refused with 400 naming it, so the caller learns to use
`/api/predictors/{uid}/run`.

**Actual:** 200, and every predictor runs over the range.

**Impact:** a caller meaning to recompute one predictor rewrites the output of every predictor for
the period range, which on a production instance is a large, unintended data write.

**Workaround in this repo:** none needed: `dhis2w_client.v{41,42,43,44}.predictors` runs a single
predictor through `POST /api/predictors/{uid}/run` and a group through
`/api/predictorGroups/{uid}/run`, and sends nothing but `startDate` and `endDate` to the run-all
route.

**How to know it's fixed:** the first request answers 400.

---

## Tracker read parameters and organisation unit scope

**Summary.** Tracker query parameters are bound by a mechanism that neither refuses an unknown name nor answers a missing required one in JSON. Unknown and singular parameter names are swallowed and widen the read, `program` is demanded on 2.43 and 2.44 even when a stage pins it and the refusal is a Tomcat HTML page, the organisation unit parameter is spelled `orgUnits` on some reads and `orgUnit` on others and on the ownership transfer it differs per major, the event `orgUnit` filter reads the enrollment owner rather than the event, and on 2.41 an ownership transfer of objects that do not exist answers 200. A scoped read can silently become an unscoped one.

**Versions affected:** 2.41.10 (5 of 8), 2.42.7 (5 of 8), 2.43.2 (7 of 8), 2.44-SNAPSHOT `c48aedc` (7 of 8). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#67](#67-get-apitrackereventsprogramstageuid-demands-program-even-though-the-stage-pins-it), [#69](#69-get-apitrackereventsprogramxorgunity-filters-by-the-enrollment-owners-org-unit-not-the-events-own-orgunit), [#91](#91-get-apitrackerevents-demands-program-unconditionally-on-v43-and-the-singular-enrollment-filter-is-silently-ignored-on-every-major), [#98](#98-get-apitrackertrackedentities-silently-ignores-every-unrecognised-query-parameter-so-the-singular-trackedentity-turns-a-uid-scoped-read-into-an-unscoped-page), [#99](#99-put-apitrackerownershiptransfer-binds-a-different-organisation-unit-parameter-on-each-major-and-the-unbound-spelling-draws-a-tomcat-html-page), [#102](#102-apitrackerenrollments-and-apitrackerevents-accept-no-scope-but-program-and-the-second-refuses-in-html-while-the-first-refuses-in-json), [#113](#113-the-tracker-reads-take-the-organisation-units-as-orgunits-on-apitrackertrackedentities-and-apitrackerenrollments-but-orgunit-on-apitrackerevents-drop-or-refuse-the-other-spelling-and-only-read-the-mode-from-orgunitmode), [#121](#121-put-apitrackerownershiptransfer-answers-200-ownership-transferred-on-v41-and-2427-for-an-organisation-unit-that-does-not-exist-and-on-v41-for-an-invented-tracked-entity-or-program).

### 67. `GET /api/tracker/events?programStage=<uid>` demands `program` even though the stage pins it

A program stage belongs to exactly one program, so a stage UID fully determines the
program - yet filtering events by stage alone is rejected, and the rejection is a
Tomcat HTML page rather than the JSON WebMessage every other tracker error uses.

**Observed on:** DHIS2 2.43 (`dhis2/core:2.43.1.0`, 2026-08-07).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: `programStage=` without `program=` answers `400 text/html`.

**Status (2026-09-11):** v43-only, confirmed: `2.42.6` and `2.41.10` answer 200 to `programStage=` without `program=` and filter by the stage (499 events against 472 on `2.41.10`), while `2.43.1` answers `400 text/html` `Required parameter 'program' is not present.`

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `GET /api/tracker/events?programStage=A03MvHHogjR` without `program` answers `400 text/html` (Tomcat page, `Required parameter 'program' is not present.`); with `program=IpHINAT79UW` it answers 200.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE (the constraint is v43-only), unchanged from 2.42.6. `GET /api/tracker/events?programStage=A03MvHHogjR` without `program` answers `200 application/json` locally and on play `stable-2-42-7`, and filters by the stage: a 200-row page carries only `A03MvHHogjR`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, locally and on play `stable-2-43-2`. `GET /api/tracker/events?programStage=A03MvHHogjR` without `program` answers `400 text/html;charset=utf-8` (the Apache Tomcat/10.1.48 page, `Required parameter 'program' is not present.`); with `program=IpHINAT79UW` it answers `200 application/json`.

**Repro:**

```bash
# Stage alone -> 400, text/html body ("Required parameter 'program' is not present.")
curl -s -u admin:district 'http://localhost:8080/api/tracker/events?programStage=A03MvHHogjR&pageSize=1'

# Stage plus its program -> 200
curl -s -u admin:district 'http://localhost:8080/api/tracker/events?program=IpHINAT79UW&programStage=A03MvHHogjR&pageSize=1'
```

**Expected:** a stage filter selects that stage's events - the program is derivable -
or at minimum the rejection arrives as a JSON WebMessage naming the constraint.

**Actual:** 400 with an HTML error page. The instance's own OpenAPI lists
`EventRequestParams.programStage` as an ordinary parameter with no documented
dependency on `program`.

**Impact:** every per-stage read must carry the program UID alongside the stage UID,
and a client parsing error bodies as JSON gets a parse failure instead of a message.

**Workaround in the dhis2w-fhir pack:** the FHIR examples target sends `program` beside
`programStage` when reading a stage's events - see `_fetch_event_responses` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py).

**Verifier:** none yet.

---

### 69. `GET /api/tracker/events?program=X&orgUnit=Y` filters by the enrollment owner's org unit, not the event's own `orgUnit`

An events listing scoped with `orgUnit=Y` selects the events of tracked entities *owned*
at `Y`, not the events recorded at `Y`. Each returned event carries an `orgUnit` field
stating where it was recorded, and that field routinely names a different unit than the
one the listing was scoped to - while an event genuinely recorded at `Y` under an owner
elsewhere is absent from `Y`'s listing entirely. The same event is served without
complaint by `GET /api/tracker/events/{uid}` and by a `?trackedEntity=`-scoped listing,
so the record is fully readable; it is only the org-unit-scoped listing that cannot see
it. Nothing in the response signals the owner-based semantics: the one `orgUnit` the
payload shows is the event's own, which is exactly the field the filter does not use.

**Observed on:** DHIS2 2.43.1, revision `9cbfbf3` (local seeded stack, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** confirmed for the first time on this seed. A staged pair (enrollment owned at one facility, event recorded at a sibling) reproduces it exactly: the listing at the event's own unit answers empty, the listing at the owner's unit returns the event with a foreign `orgUnit`, and the `trackedEntity=` scope returns it correctly. The 2026-08-21 verifier note is discharged.

**Status (2026-09-11):** STILL on all three: the event is returned only under the enrollment owner's organisation unit, not its own.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The staged event is recorded at `g8upMTyEZGZ` in an enrollment owned at `DiszpKrYNg8`. It is absent from `?program=IpHINAT79UW&orgUnit=g8upMTyEZGZ` and appears, with its foreign `orgUnit`, under `orgUnit=DiszpKrYNg8`. The `trackedEntity=` scope returns it correctly.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The staged event `W42DEv06901` is recorded at Sam Lean's MCHP `H0OkaM4ReRK` in enrollment `W42DEn00004` owned at Mokoba MCHP `xt08cuqf1ys`. It is absent from `?program=IpHINAT79UW&orgUnit=H0OkaM4ReRK&orgUnitMode=SELECTED` (6 events, none foreign) and appears, with its foreign `orgUnit`, under `orgUnit=xt08cuqf1ys` (3 events, 1 foreign). The `trackedEntity=` scope returns it correctly.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The staged event `W43DEv06901` is recorded at Sam Lean's MCHP `H0OkaM4ReRK` in enrollment `W43DEn00004` owned at Mokoba MCHP `xt08cuqf1ys`. It is absent from `?program=IpHINAT79UW&orgUnit=H0OkaM4ReRK&orgUnitMode=SELECTED` (6 events, none foreign) and appears, with its foreign `orgUnit`, under `orgUnit=xt08cuqf1ys` (3 events, 1 foreign). The `trackedEntity=` scope returns it correctly.

**Repro** (read-only, `admin:district`, Sierra Leone seed plus the ANC e2e load set):

```bash
# The event's own record: recorded at Kamasikie MCHP (ZxuSbAmsLCn).
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/events/UjSVkfcz37F?fields=event,orgUnit,enrollment,trackedEntity'
# {"event":"UjSVkfcz37F","enrollment":"nhLohCMBf87","trackedEntity":"JfLRdItcS4o","orgUnit":"ZxuSbAmsLCn"}

# Its enrollment - the ownership record - sits at Kathombo MCHP (yEU926iVAJJ).
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/JfLRdItcS4o?program=IpHINAT79UW&fields=trackedEntity,enrollments%5Benrollment,orgUnit%5D'
# {"trackedEntity":"JfLRdItcS4o","enrollments":[{"enrollment":"nhLohCMBf87","orgUnit":"yEU926iVAJJ"}]}

# Listing events at the unit the event was recorded at does not return it - and does
# return events recorded elsewhere, because their owner sits at this unit.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/events?program=IpHINAT79UW&orgUnit=ZxuSbAmsLCn&fields=event,orgUnit'
# {"events":[{"event":"Qk6940OxXxr","orgUnit":"bPHn9IgjKLC"},{"event":"MiX5xxb0CkS","orgUnit":"C1tAqIpKB9k"}]}

# Listing at the owner's unit is where the event appears.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/events?program=IpHINAT79UW&orgUnit=yEU926iVAJJ&fields=event,orgUnit'
# {"events":[{"event":"UjSVkfcz37F","orgUnit":"ZxuSbAmsLCn"},{"event":"UKC8b8LyhQh","orgUnit":"YXdC9hjYPqQ"}]}

# A trackedEntity-scoped listing serves it regardless of unit.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/events?program=IpHINAT79UW&trackedEntity=JfLRdItcS4o&fields=event,orgUnit'
# {"events":[{"event":"UjSVkfcz37F","orgUnit":"ZxuSbAmsLCn"},{"event":"UKC8b8LyhQh","orgUnit":"YXdC9hjYPqQ"}]}
```

**Expected:** `orgUnit=Y` on an events listing selects events whose own `orgUnit` is `Y` -
the field every returned event carries and the natural reading of "the events at this
facility". At minimum, a listing filtered on one org unit should not return events whose
only `orgUnit` field names a different one.

**Actual:** the filter matches the enrollment owner's org unit. An event recorded at a
unit other than its owner is invisible to the listing scoped to its own unit, appears
under the owner's unit instead, and every "outreach" event (owner at the home facility,
service delivered elsewhere) is filed under a unit its payload never mentions.

**Impact:** any per-facility read-back over `?program=&orgUnit=` silently misses events
recorded away from the owner unit and silently includes foreign ones - a count per
facility built this way is wrong in both directions the moment a program captures
events outside the enrolling unit.

**Workaround in this repo:** none needed in shipped code - no shipped path lists events
by `orgUnit`. Read-backs that must find every event of a submission are owner-aware:
they scope by `?trackedEntity=` (which serves the enrollment's events whatever unit each
was recorded at) or fetch by event UID.

**Verifier status (2.43.1, `9cbfbf3`, 2026-08-21):** the repro above does not run against the
current local seed and needs re-staging before it can. Event `UjSVkfcz37F` and tracked entity
`JfLRdItcS4o` both answer `404 E1005`; the two org units it names, Kamasikie MCHP
(`ZxuSbAmsLCn`) and Kathombo MCHP (`yEU926iVAJJ`), still exist. The seed carries no
owner/record divergence at all to substitute them with: across the 500 `IpHINAT79UW`
enrollments and their 971 events, every event's own `orgUnit` equals its enrollment's, and 25
org units sampled from that set return exactly their own events under `?program=&orgUnit=`
with no foreign unit in the result. The behaviour is therefore neither confirmed nor
contradicted here — it needs a tracked entity whose owner sits at one unit and whose event was
recorded at another, which this seed does not build. Restage that pair before re-reading the
entry as refuted.

```bash
curl -s -u admin:district 'http://localhost:8080/api/tracker/events/UjSVkfcz37F?fields=event,orgUnit'
# -> 404 {"message":"Event with id UjSVkfcz37F could not be found.","errorCode":"E1005"}

# Owner/record divergence across the whole programme: zero.
curl -s -u admin:district 'http://localhost:8080/api/tracker/enrollments?program=IpHINAT79UW&orgUnitMode=ACCESSIBLE&pageSize=2000&fields=enrollment,orgUnit,events' \
  | python3 -c "import sys,json;e=json.load(sys.stdin)['enrollments'];v=[(x['enrollment'],y['event']) for x in e for y in x.get('events',[]) if y.get('orgUnit')!=x['orgUnit']];print(len(e),'enrollments,',sum(len(x.get('events',[])) for x in e),'events,',len(v),'divergent')"
# -> 500 enrollments, 971 events, 0 divergent
```

**Verifier:** none yet.

---

### 91. `GET /api/tracker/events` demands `program` unconditionally on v43, and the singular `enrollment=` filter is silently ignored on every major

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`) and play
`2.41.10` / `2.42.7` / `2.43.2`.

Two independent defects meet on the same request. The `program` requirement extends #67,
which records the same demand for `programStage=`; the ignored `enrollment=` parameter is
the shape #90 records on `/api/tracker/trackedEntities`, except there the singular form is
at least refused.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** both halves STILL (HTML 400 without `program`; singular `enrollment=` dropped). One sub-claim flips: the live document now declares 42 query parameters on `/api/tracker/events/`, including `program` (not marked required) and the plural `enrollments`; the singular `enrollment` is still undeclared.

**Status (2026-09-11):** leg (a) is v43-only and leg (b) holds on all three. On `2.42.6` and `2.41.10` bare `/api/tracker/events`, `?enrollment=`, `?orgUnit=` and `?bogusParam=` all answer `200 application/json`, while `2.43.1` refuses every form without `program` with the Tomcat `400 text/html` page. Leg (b) is cross-major: `program=IpHINAT79UW&enrollment=GIsJb4sB2XH` returns 200 events across 102 enrollments — the whole page — against 2 events in 1 enrollment for `enrollments=`, with the sibling convention inverted the same way on every major. The document declares 42 parameters on `2.42.6` and `2.43.1` and 40 on `2.41.10`, **none** marked `required`, and declares `enrollments` while the singular `enrollment` is declared nowhere.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, both legs. (a) Every `/api/tracker/events` form without `program` (bare, `enrollment=`, `enrollments=`, `orgUnit=`, `bogusParam=`) answers `400 text/html` with "Required parameter 'program' is not present.", while the document's `400` declares only JSON media types. (b) `enrollment=` is dropped (the whole program comes back) where `enrollments=` filters, and `trackedEntity=` filters where `trackedEntities=` is dropped. The document declares 42 parameters, none marked required, and no singular `enrollment`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; `GET /api/tracker/events` without `program` answers `400 text/html`, and `enrollment=` returns 200 events where `enrollments=` returns 2; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL, as on 2.42.6: leg (a) is v43-only and leg (b) holds. Bare `/api/tracker/events`, `?enrollment=`, `?enrollments=`, `?orgUnit=` and `?bogusParam=` all answer `200 application/json` without `program`. Beside `program=IpHINAT79UW` the singular `enrollment=W42DEn00002` returns the 100-row page across 53 enrollments while `enrollments=` returns its 1 event, and `trackedEntity=` filters (1) while `trackedEntities=` is dropped (100). The document declares 42 parameters on `/api/tracker/events/`, none required, with `program` and the plural `enrollments` and no singular `enrollment`.

**Repro:**

```bash
# (a) The v43 refusal has nothing to do with `enrollment` — `program` is unconditional.
for Q in "" "?enrollment=lzStAKiuDKs" "?orgUnit=y77LiPqLMoq" "?bogusParam=x" "?program=PrAncCare01"; do
  curl -s -u admin:district -o /dev/null -w "$Q -> %{http_code} %{content_type}\n" \
    "http://localhost:8080/api/tracker/events$Q"
done
#  -> 400 text/html   (every form without `program`)
#  ?program=PrAncCare01 -> 200 application/json

curl -s -u admin:district "http://localhost:8080/api/tracker/events" \
  | python3 -c "import sys,re;print(re.sub('<[^>]+>',' ',sys.stdin.read()))" | grep -i required
# -> Required parameter 'program' is not present.   (inside a Tomcat error page)

# Per major, GET only:
for V in dev-2-41 dev-2-42 dev-2-43; do
  curl -s -m 30 -u admin:district -o /dev/null -w "$V %{http_code} %{content_type}\n" \
    "https://play.im.dhis2.org/$V/api/tracker/events?enrollment=JMgRZyeLWOo"; done
# dev-2-41 200 application/json    dev-2-42 200 application/json    dev-2-43 400 text/html

# (b) The singular `enrollment=` does not filter. Compare against the plural.
curl -s -u admin:district \
  "http://localhost:8080/api/tracker/events?enrollment=lzStAKiuDKs&program=PrAncCare01&fields=event,enrollment&pageSize=100"
# -> all 9 events of the program, across 4 distinct enrollments — the same 9 that
#    ?program=PrAncCare01 alone returns.
curl -s -u admin:district \
  "http://localhost:8080/api/tracker/events?enrollments=lzStAKiuDKs&program=PrAncCare01&fields=event,enrollment&pageSize=100"
# -> 2 events, all from lzStAKiuDKs.

# (c) The same endpoint takes the OTHER convention for the sibling filter: `trackedEntity`
#     is singular and filters, `trackedEntities` is plural and is ignored.
for Q in trackedEntity trackedEntities enrollment enrollments; do
  echo -n "$Q -> "; curl -s -u admin:district \
    "http://localhost:8080/api/tracker/events?program=PrAncCare01&$Q=<uid>&fields=event&pageSize=100" \
    | python3 -c "import sys,json;print(len(json.load(sys.stdin)['events']))"
done
# trackedEntity  -> 1   (filtered)      enrollment  -> 5   (ignored, = the whole program)
# trackedEntities-> 5   (ignored)       enrollments -> 1   (filtered)
```

**Expected:** (a) `program` is inferable from an enrollment or a stage UID, and if it is
genuinely required the refusal is a DHIS2 JSON error naming the missing parameter, not a
Tomcat HTML page. (b) an unrecognised query parameter is refused, as `/api/tracker/trackedEntities`
refuses the singular `trackedEntity=` with `400 E1003`.

**Actual:** (a) on v43 every request to `/api/tracker/events` without `program` answers
`400 text/html` — a bare call, an unknown parameter, an org unit, an enrollment, the plural
`enrollments`, all the same. The diagnosis `Required parameter 'program' is not present.`
exists only inside the Tomcat error page, where a JSON client gets a parse failure instead
of an error code. v41 and v42 answer `200 application/json` without `program`, so this is a
v43 constraint. (b) the singular `enrollment=` is accepted and dropped on all three majors:
the response is a `200` carrying the whole program's events with nothing saying the filter
was discarded. The sibling filter on the same endpoint takes the opposite convention — the
singular `trackedEntity=` is the one that filters and the plural `trackedEntities=` is the
one silently dropped — so there is no rule a caller can learn, only two spellings to
memorise. Neither `program` nor `enrollments` appears in
`GET /api/openapi/openapi.json?path=/api/tracker/events`, which declares no query parameters
for the endpoint beyond the seven `*IdScheme` ones — so neither the requirement nor the
correct spelling is discoverable from the document.

**Impact:** (b) is the worse half. A caller that has an enrollment and asks for its events
gets a plausible `200` full of other enrollments' events, and only a count check reveals it.
(a) means a caller that forgets `program` gets an unparseable body instead of a diagnosis,
and compounds #89, because reconstructing a collection query is the only way to read a
soft-deleted event.

**Workaround in this repo:** `list_events` sends the enrollment filter as the plural
`enrollments` and the tracked-entity filter as the singular `trackedEntity`, the spellings
DHIS2 honours, while the Python keyword and the CLI option stay `enrollment` /
`tracked_entity`. See `list_events` in
`packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/tracker/service.py`; the tracker
reads also pass `program` alongside, per the #67 workaround.

**How to know it's fixed:** `GET /api/tracker/events?enrollments=<uid>` returns `200` on v43
without `program`, or refuses with a DHIS2 JSON error naming it; and the singular
`enrollment=` is refused rather than dropped.

**Verifier:** none yet.

---

### 98. `GET /api/tracker/trackedEntities` silently ignores every unrecognised query parameter, so the singular `trackedEntity=` turns a UID-scoped read into an unscoped page

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`), Sierra Leone
demo database. Surfaced while measuring whether a `lastUpdated` cursor can drive an incremental
sync of the tracker.

**Status (2026-09-07):** legs (a) and (b) STILL on `2.43.1.0`, `stable-2-43-1`, `dev-2-43`, `stable-2-42-6` and `dev-2-42`: the singular `trackedEntity=` and an invented parameter are both accepted and dropped. On both v41 channels the singular `trackedEntity=` scopes the read (one entity) and the v41 document declares it, so the disclosure shape is v42/v43-only. Leg (c) flips: the document now declares 37 query parameters for `/api/tracker/trackedEntities` (most as `$ref`s into `TrackedEntityRequestParams.*`), still without the singular spelling.

**Status (2026-09-11):** legs (a) and (b) are v42/v43-only and leg (c) is flipped on every major. On `2.41.10` the document declares the **singular** `TrackedEntityRequestParams.trackedEntity` and the endpoint honours it: `?orgUnitMode=ACCESSIBLE&trackedEntity=w9wDBv99aRt` with no other scope answers 200 with exactly that entity (no `E1003`), and beside `program=` it filters to 1 of 50, where `2.42.6` and `2.43.1` return the whole 50-row page. Leg (c) no longer holds anywhere: all three documents declare 37 parameters, 30 of them as `TrackedEntityRequestParams.*` `$ref`s. What survives cross-major is the generic swallow — `totallyBogusParam=w9wDBv99aRt` answers 200 with the whole page on every major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** PARTIAL, as on v42/v43: legs (a) and (b) hold and leg (c) stays flipped. With no scope the singular `trackedEntity=` draws ``400 E1003 "Either `program`, `trackedEntityType` or `trackedEntities` should be specified"``, and beside `program=IpHINAT79UW` the singular and `totallyBogusParam=` both return the 50-row page while `trackedEntities=` returns 1. The document declares 37 parameters, 30 of them `TrackedEntityRequestParams.*` `$ref`s, with the plural and without the singular.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; the singular `trackedEntity=` and an invented `totallyBogusParam=` both return the whole 50-row page; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL for legs (a) and (b), leg (c) stays flipped, as on 2.42.6. With no scope the singular `trackedEntity=` draws ``400 E1003 "Either `program`, `trackedEntityType` or `trackedEntities` should be specified"`` while the plural alone answers 200; beside `program=IpHINAT79UW` the singular and `totallyBogusParam=` both return the whole 50-row page while `trackedEntities=` returns 1. The document declares 37 parameters on `/api/tracker/trackedEntities/`, 30 of them `TrackedEntityRequestParams.*` `$ref`s, with the plural and without the singular.

**Repro:**

```bash
B=http://localhost:8080; A=admin:district
TE=w9wDBv99aRt   # any tracked entity of the Child Programme

# (a) With no scope at all, the endpoint refuses — and its own message names the PLURAL spelling.
curl -s -u $A "$B/api/tracker/trackedEntities?ouMode=ACCESSIBLE&trackedEntity=$TE"
# -> {"httpStatus":"Bad Request","httpStatusCode":400,"status":"ERROR",
#     "message":"Either `program`, `trackedEntityType` or `trackedEntities` should be specified",
#     "errorCode":"E1003"}
#
#    The 400 is about the missing scope, not about the parameter. The plural is accepted alone:
curl -s -u $A -o /dev/null -w 'plural alone -> %{http_code}\n' \
  "$B/api/tracker/trackedEntities?ouMode=ACCESSIBLE&trackedEntities=$TE"
# -> plural alone -> 200

# (b) With a scope present, the singular is accepted and dropped — as is any invented name.
for Q in trackedEntity trackedEntities totallyBogusParam; do
  echo -n "  $Q -> "
  curl -s -u $A "$B/api/tracker/trackedEntities?program=IpHINAT79UW&ouMode=ACCESSIBLE&pageSize=50&fields=trackedEntity&$Q=$TE" \
    | python3 -c "import sys,json;print(len(json.load(sys.stdin)['trackedEntities']),'entities')"
done
#   trackedEntity     -> 50 entities   (ignored — the whole page)
#   trackedEntities   ->  1 entities   (filtered)
#   totallyBogusParam -> 50 entities   (ignored — the whole page)

# (c) The OpenAPI document declares neither spelling, nor any other query parameter
#     this endpoint honours.
curl -s -u $A "$B/api/openapi/openapi.json?path=/api/tracker/trackedEntities" | python3 -c "
import sys,json
ops=json.load(sys.stdin)['paths']['/api/tracker/trackedEntities/']
print(sorted(q['name'] for q in ops['get']['parameters']))"
# -> ['categoryOptionComboIdScheme', 'categoryOptionIdScheme', 'dataElementIdScheme',
#     'idScheme', 'orgUnitIdScheme', 'programIdScheme', 'programStageIdScheme']
#    No program, no trackedEntityType, no trackedEntities, no filter, no updatedAfter,
#    no includeDeleted.
```

**Expected:** an unrecognised query parameter is refused, so a caller learns that the filter it
asked for was not applied. Failing that, at minimum the near-miss spelling of a filter the
endpoint does support is refused rather than dropped.

**Actual:** unrecognised parameters are accepted and discarded with a `200` and nothing in the
body saying so. The singular `trackedEntity=` is one of them, and it is the worst one: it is the
obvious spelling, it is the spelling the sibling `/api/tracker/events` endpoint *does* honour
(#91), and the parameter it near-misses is the only way to address one entity on this endpoint
now that the item route refuses soft-deleted rows (#89). A caller that asks for one entity by
UID gets a full page of other people's records and a `200`.

Two entries in this file record the opposite belief and are wrong on this point: #91's *Expected*
says `/api/tracker/trackedEntities` "refuses the singular `trackedEntity=` with `400 E1003`" — it
does not; the E1003 in that observation came from the absent scope. #90's repro passes
`trackedEntity=$TE` alongside no scope parameter and reads the result as a UID-addressed listing;
with a scope added, that query returns the page rather than the entity. The finding #90 records
still stands — an attribute-filtered search does drop soft-deleted rows — but its second `curl`
should use `trackedEntities=`.

**Impact:** a UID-scoped read that silently becomes an unscoped page is a disclosure shape, not
merely a wrong answer: the caller believes it fetched one person and holds fifty. Any client that
counts results will notice; any client that takes `instances[0]` will not, and will attribute one
person's data to another. For an incremental syncer the same hole swallows `updatedAfter` and
`includeDeleted` if either is ever misspelled — and #89 has already established that
`includeDeleted` is the only way to see a deletion, so a typo there is silent permanent data loss
in the consumer.

**Workaround in the dhis2w-fhir pack:** tracked-entity reads address one entity by the plural
`trackedEntities=` or by the item route, never by the singular. The FHIR facade's
`fetch_tracked_entity` in
[`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py) uses the item route
`GET /api/tracker/trackedEntities/{uid}` and so is unaffected. The measurement that surfaced
this is written up in [the dhis2w-fhir `design/projection` page](https://winterop-com.github.io/dhis2w-fhir/design/projection/) section 3.4.

**How to know it's fixed:** query (b) with `trackedEntity=` either returns one entity or answers
a DHIS2 JSON error naming the parameter it did not recognise, and the OpenAPI document in (c)
declares the query parameters the endpoint honours.

**Verifier:** none yet.

---

### 99. `PUT /api/tracker/ownership/transfer` binds a different organisation-unit parameter on each major, and the unbound spelling draws a Tomcat HTML page

The ownership-transfer endpoint takes its target organisation unit under a
different name on each supported major, and each major's OpenAPI document
agrees with its own binder — so there is no spelling a cross-version caller can
send. `2.41.10` binds `ou` and declares only `ou`; `2.42.6` declares and binds
both; `2.43.1` binds `orgUnit` and declares only `orgUnit`. On the two majors
that bind one spelling, sending the other is refused by the servlet container as
`text/html` rather than by DHIS2 as a `WebMessage`, so a client that decodes
error bodies as JSON fails on the parse instead of on the message that would
have named the parameter.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks, `admin:district`. The Web API documentation
for the endpoint gives `ou`
(`https://docs.dhis2.org/en/develop/using-the-api/dhis-core-version-master/tracker.html`, "Tracker
Ownership Transfer").

**Status (2026-09-07):** STILL on `2.43.1.0` (local): `ou` is refused with a `400 text/html` Tomcat page and `orgUnit` binds. The documents disagree per major: v41 declares `ou` (required) and no `orgUnit`, v42 declares both, v43 declares `orgUnit` alone.

**Status (2026-09-11):** INVERTED on `2.41.10` and FIXED on `2.42.6`, which is why the entry above is written as a per-major binder split rather than as one defect. On `2.41.10` the document declares `ou` and no `orgUnit`, and the wire agrees — `ou=` binds and `orgUnit=` draws the Tomcat page, `400 text/html` whose message reads "Required request parameter &#39;ou&#39; for method parameter type String is not present". On `2.42.6` neither defect exists: both spellings are declared, `ou=` binds and answers byte-identically to `orgUnit=`, sending both draws `E1003 "Only one parameter of 'ou' and 'orgUnit' must be specified..."`, and omitting both draws a JSON `E1003`. On `2.43.1` the entry's original reading holds unchanged. What v41 does with the bound call is worse and has its own entry (#121).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, with the v43 binding. `ou=` answers `400 text/html` "Required parameter 'orgUnit' is not present.", while `orgUnit=` binds and reaches `404 E1005 "Program with id bbbbbbbbbbb could not be found."` as JSON. The document declares `orgUnit`, `program` and `trackedEntity`, all required, no `ou`, and an `application/json` `400`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL; `ou=` draws `400 text/html` and `orgUnit=` answers `404 application/json`; see the v43 column of the OpenAPI document section.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** FIXED on v42, unchanged from 2.42.6. With invented UIDs, `ou=` and `orgUnit=` both bind and answer the identical `404 application/json` `E1005 "Program with id bbbbbbbbbbb could not be found."`; omitting both draws `400 application/json E1003 "Required request parameter 'orgUnit' is not present"`, and sending both draws `400 E1003 "Only one parameter of 'ou' and 'orgUnit' must be specified. Prefer 'orgUnit' as 'ou' will be removed."`. No Tomcat page on any form. The document declares `orgUnit` and `ou` (neither required), `program` and `trackedEntity` required, and `application/json` for `400`.

**Repro** (read-only — every UID below is deliberately non-existent, so no ownership can move; the
difference in *where* each call fails is the finding):

```bash
Q='trackedEntity=aaaaaaaaaaa&program=bbbbbbbbbbb'

# 2.43.1 — `ou` is unbound and the container refuses:
curl -s -u admin:district -X PUT "http://localhost:8080/api/tracker/ownership/transfer?$Q&ou=ccccccccccc"
# -> HTTP 400 text/html   <p><b>Message</b> Required parameter &#39;orgUnit&#39; is not present.</p>
curl -s -u admin:district -X PUT "http://localhost:8080/api/tracker/ownership/transfer?$Q&orgUnit=ccccccccccc"
# -> HTTP 404 {"status":"ERROR","message":"Program with id bbbbbbbbbbb could not be found.","errorCode":"E1005"}

# 2.41.10 — exactly the other way round:
curl -s -u admin:district -X PUT "http://localhost:8080/api/tracker/ownership/transfer?$Q&orgUnit=ccccccccccc"
# -> HTTP 400 text/html   Required request parameter &#39;ou&#39; for method parameter type String is not present
curl -s -u admin:district -X PUT "http://localhost:8080/api/tracker/ownership/transfer?$Q&ou=ccccccccccc"
# -> HTTP 200 {"status":"OK","message":"Ownership transferred"}      (#121 — for UIDs that do not exist)

# 2.42.6 — both spellings bind, and omitting both is a DHIS2 error body:
curl -s -u admin:district -X PUT "http://localhost:8080/api/tracker/ownership/transfer?$Q"
# -> HTTP 400 {"status":"ERROR","message":"Required request parameter 'orgUnit' is not present","errorCode":"E1003"}
# sending both draws E1003 "Only one parameter of 'ou' and 'orgUnit' must be specified..."

# What each instance declares:
curl -su admin:district localhost:8080/api/openapi/openapi.json \
  | jq -c '[.paths."/api/tracker/ownership/transfer".put.parameters[]|[.name,.required]]'
# 2.43.1 -> [["orgUnit",true],["program",true],["trackedEntity",true]]
# 2.42.6 -> [["orgUnit",null],["ou",null],["program",true],["trackedEntity",true]]
# 2.41.10 -> [["ou",true],["program",true],["trackedEntity",false],["trackedEntityInstance",false]]
#            (v41 spells its path keys without the `/api` prefix, #123)
```

**Expected:** one parameter name for one endpoint across majors, matching the documentation; and a
missing-required-parameter refusal arriving as a DHIS2 `WebMessage` in the `application/json` shape
the endpoint's own OpenAPI entry declares for its `400`.

**Actual:** three majors, three bindings, and on two of them the refusal for the wrong spelling is
a container-generated HTML page — a body shape the document does not mention for any status on this
path. `2.42.6` is the only major that both accepts the documented `ou` and answers in JSON
throughout.

**Impact:** every caller written from the documentation fails on v43, every caller written from a
v43 document fails on v41, and neither learns why from a machine-readable body. This is the same
HTML-400 shape #67, #91 and #102 record on other tracker endpoints; the per-major parameter split
is this entry's own.

**Workaround in this repo:** no shipped path transfers ownership, so nothing carries a workaround
today. A future caller reads the parameter name from the connected instance's own OpenAPI document
rather than pinning one spelling, and treats a non-JSON `400` from a tracker endpoint as a
parameter-binding failure.

**How to know it's fixed:** one spelling binds on all three majors (or both bind everywhere, as on
`2.42.6`), and the missing-parameter refusal is a DHIS2 JSON error body on every major.

**Verifier:** none yet.

---

### 102. `/api/tracker/enrollments` and `/api/tracker/events` accept no scope but `program`, and the second refuses in HTML while the first refuses in JSON

**What a caller is trying to do.** Poll the tracker collections on a `lastUpdated`
cursor, scoped the way the tracked entity collection is scoped. `GET /api/tracker/trackedEntities`
takes `trackedEntityType=` and answers a filtered, paged, tombstone-carrying page. Its two siblings
take neither `trackedEntityType=` nor no scope at all.

**Version observed:** DHIS2 2.43.1 (`dhis2/core:2.43.1`, seeded Sierra Leone demo database).

**Status (2026-09-07):** STILL on `2.43.1.0` (local) and on both v43 channels; v43-only: on all four v41 and v42 channels `enrollments?trackedEntityType=`, `enrollments` with no scope and `events` with no scope answer 200 JSON.

**Status (2026-09-11):** v43-only, confirmed on both sides. On `2.43.1` all five requests of the table answer exactly as the entry records, and the Tomcat page the entry quotes only as far as its `<title>` carries the line `<p><b>Message</b> Required parameter &#39;program&#39; is not present.</p>` — it names `program` in the same words the JSON sibling's `E1003 "Program is mandatory"` does, so the two refusals differ only in envelope (`text/html` against `application/json`) on the same `Accept: application/json` request. On `2.41.10` none of it reproduces: all five requests answer `200 application/json`, with neither the `E1003` nor the HTML refusal. On `2.42.6` none of it reproduces either: all five requests answer `200 application/json`, each a real paged collection with a `nextPage` in its pager, because `/api/tracker/events` requires no `program` on that major and the `MissingServletRequestParameterException` that writes v43's Tomcat page never fires.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `trackedEntities?trackedEntityType=` answers `200`, while `enrollments?trackedEntityType=` and unscoped `enrollments` answer `400 application/json {"errorCode":"E1003","message":"Program is mandatory"}`. Unscoped `events` answers `400 text/html` (the Tomcat page, "Required parameter 'program' is not present.") even with `Accept: application/json`, and `events?program=IpHINAT79UW` answers `200`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE (v43-only), unchanged from 2.42.6. With `Accept: application/json`, `trackedEntities?trackedEntityType=`, `enrollments?trackedEntityType=`, `enrollments` with no scope, `events` with no scope and `events?program=IpHINAT79UW` all answer `200 application/json` with a paged collection carrying a `nextPage`, locally and on play `stable-2-42-7`; neither the `E1003 "Program is mandatory"` nor the Tomcat page appears.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, locally and on play `stable-2-43-2`. With `Accept: application/json`, `trackedEntities?trackedEntityType=nEenWmSyUEp` answers `200` (under `ouMode` or `orgUnitMode`), while `enrollments?trackedEntityType=` and unscoped `enrollments` answer `400 application/json {"errorCode":"E1003","message":"Program is mandatory"}`. Unscoped `events` answers `400 text/html` (the Tomcat page, "Required parameter 'program' is not present."), and `events?program=IpHINAT79UW` answers `200`.

**Repro.**

```bash
# The tracked entity collection: scoped by type, answers a page.
curl -s -g -u admin:district -H 'Accept: application/json' \
  "http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&fields=trackedEntity&pageSize=1"

# Its sibling, same scope: a JSON refusal naming a parameter that is not what was asked for.
curl -s -g -u admin:district -H 'Accept: application/json' \
  "http://localhost:8080/api/tracker/enrollments?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&fields=trackedEntity&pageSize=1"

# The same query with no scope at all: the identical refusal.
curl -s -g -u admin:district -H 'Accept: application/json' \
  "http://localhost:8080/api/tracker/enrollments?ouMode=ACCESSIBLE&fields=trackedEntity&pageSize=1"

# The third sibling, no scope: a Tomcat HTML error page, on a request that asked for JSON.
curl -s -g -u admin:district -H 'Accept: application/json' \
  "http://localhost:8080/api/tracker/events?ouMode=ACCESSIBLE&fields=event&pageSize=1"
```

**Expected.** Either all three collections accept the same scoping parameters, or the two that do
not say so in the same content type as the one that does. A caller that asked for
`application/json` and reached a Spring-managed API endpoint should not be handed a Tomcat error
page.

**Actual.**

| Request | Answer |
| --- | --- |
| `trackedEntities?trackedEntityType=…` | 200, a page |
| `enrollments?trackedEntityType=…` | 400 JSON, `{"errorCode":"E1003","message":"Program is mandatory"}` — naming a parameter the caller did not pass, rather than the one it did |
| `enrollments` with no scope | 400 JSON, the identical `E1003 "Program is mandatory"` |
| `events` with no scope | **400 `text/html`** — `<!doctype html><html lang="en"><head><title>HTTP Status 400 – Bad Request</title>…`, with `Accept: application/json` on the request |
| `events?program=IpHINAT79UW` | 200, a page |

Two separate surprises. The first is that `trackedEntityType=` is silently useless on
`/api/tracker/enrollments` — it is not rejected as an unknown parameter, it is simply not the scope
the endpoint wants, and the refusal names `program` instead (which compounds
[#98](#98-get-apitrackertrackedentities-silently-ignores-every-unrecognised-query-parameter-so-the-singular-trackedentity-turns-a-uid-scoped-read-into-an-unscoped-page):
unrecognised tracker query parameters are ignored rather than refused, so nothing tells the caller
its scope did nothing). The second is the content type: two sibling collections under one path
prefix refuse the same shape of mistake, one in the API's own error envelope and one in the servlet
container's HTML.

**Workaround applied in the dhis2w-fhir pack.** A sync's enrollment poll is scoped by programme, walking the
programmes the published guide names rather than the tracked entity types the register serves —
`poll_enrollments` in
[`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py), over
`TrackedEntityIndex.program_uids()`. The event collection is not polled at all, for a reason that
is about the projection rather than about this bug
(`dhis2w_fhir_serve.projection.base.ProjectionEndpoint`), so the HTML refusal costs this repo
nothing today and would cost the next caller a parse error.

**How to know it's fixed:** the three tracker collections accept the same scoping parameters, or
`/api/tracker/events` answers a scope refusal as `application/json` with an `errorCode`, the way
`/api/tracker/enrollments` does.

**Verifier:** none yet.

---

### 113. The tracker reads take the organisation units as `orgUnits` on `/api/tracker/trackedEntities` and `/api/tracker/enrollments` but `orgUnit` on `/api/tracker/events`, drop or refuse the other spelling, and only read the mode from `orgUnitMode`

The three tracker reads take the same organisation unit scoping, but on 2.42 and 2.43 they
do not agree on the query key that carries the mode. `events` honours `orgUnitMode` and
silently ignores `ouMode`; `trackedEntities` and `enrollments` honour `ouMode` and silently
ignore `orgUnitMode`. An ignored key is not an error: the read proceeds in the default mode,
`SELECTED`, and for the national root that is an empty page. Sending both keys is not a way
out: with both present, `trackedEntities` and `enrollments` answer the empty page as well.
On 2.41 every read honours both keys.

**Observed on:** DHIS2 2.42.7-SNAPSHOT (`play.im.dhis2.org/dev-2-42`) and 2.43
(`play.im.dhis2.org/dev-2-43`), 2026-09-05. Not present on 2.41 (`dev-2-41`).

**Status on the released `2.41.9.1`, `2.42.6` and `2.43.1` (play stable channels and local stacks, 2026-09-07):**
the key that differs per read is the organisation unit one, not the mode. Against Bo
(`O6uvpzGd5pu`, 2097 of 19029 tracked entities in the Child Programme):

**Status (2026-09-11):** STILL on `2.42.6` and `2.43.1`; on `2.41.10` nothing is silently dropped, because the events read refuses instead. `2.41.10` honours all four combinations of `orgUnit`/`orgUnits` against `ouMode`/`orgUnitMode` on tracked entities and on enrollments (66 rows each), honours the singular `orgUnit` on events with either mode key (126 rows), and **refuses** the plural on events outright with `400 "At least one org unit is required for orgUnitMode: DESCENDANTS. Please add one org unit or use a different orgUnitMode."` So the spelling split itself holds on every major and the silent-drop half is v42/v43-only. The client and core tracker reads and the fhir-serve polls send the per-endpoint keys already.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, the same table as 2.42.6 and 2.43.1. Against Bo in the Child Programme, tracked entities and enrollments give `orgUnits+orgUnitMode` 68, `orgUnit+ouMode` 502 (both keys dropped, whole programme), `orgUnits+ouMode` 0 and `orgUnit+orgUnitMode` 400; events give `orgUnit+orgUnitMode` 130, `orgUnit+ouMode` 0, `orgUnits+orgUnitMode` 400 and `orgUnits+ouMode` 975 (both dropped).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, the same table as rev `b732899` (Bo: 68 / 502 / 0 / 400 on tracked entities and enrollments, 130 / 0 / 400 / 975 on events). The tracked-entity refusal for `orgUnit` + `orgUnitMode` reads `400 E1003 "At least one org unit or tracked entity is required for orgUnitMode: DESCENDANTS. Please add one of the two or use a different orgUnitMode."`; enrollments and events keep "At least one org unit is required".

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, the same table as 2.42.6. Against Bo in the Child Programme (totals with `totalPages=true`), tracked entities and enrollments give `orgUnits+orgUnitMode` 70, `orgUnit+ouMode` 504 (both keys dropped, whole programme), `orgUnits+ouMode` 0 and `orgUnit+orgUnitMode` 400; events give `orgUnit+orgUnitMode` 129, `orgUnit+ouMode` 0, `orgUnits+orgUnitMode` 400 and `orgUnits+ouMode` 974 (both dropped). The tracked-entity refusal now reads `400 "At least one org unit or tracked entity is required for orgUnitMode: DESCENDANTS. Please add one of the two or use a different orgUnitMode."` (the 2.44 wording), while enrollments and events keep "At least one org unit is required". Counts include the four tracked entities staged in Bo for this batch.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, the same table as 2.43.1 and 2.42.7 (the same counts, on the same seed with four tracked entities staged in Bo), and the same change of evidence: the tracked-entity refusal reads the 2.44 wording "At least one org unit or tracked entity is required for orgUnitMode: DESCENDANTS...", while enrollments and events keep "At least one org unit is required".

```
                                          2.41.9.1   2.42.6    2.43.1
trackedEntities  orgUnits + orgUnitMode    2098       2097      2097     honoured
trackedEntities  orgUnit  + ouMode         2098       19029     19029    both dropped: the whole programme
trackedEntities  orgUnits + ouMode         2098       0         0        mode dropped, SELECTED at a district
trackedEntities  orgUnit  + orgUnitMode    2098       400       400      "At least one org unit ... is required"
enrollments      (same four rows)          same       same      same
events           orgUnit  + orgUnitMode    4141       4140      4140     honoured
events           orgUnit  + ouMode         4141       0         0        mode dropped
events           orgUnits + orgUnitMode    400        400       400      refused on every release
```

So on 2.42.6 and 2.43.1 the mode rides `orgUnitMode` on all three reads and `ouMode` is
dead; the tracked entity and enrollment reads want the plural `orgUnits` and silently drop
the singular, which turns a district read into an unscoped one; the event read wants the
singular `orgUnit` and refuses the plural. 2.41.9.1 honours every spelling. `orgUnitMode=ACCESSIBLE`
with no units is accepted on all three.

**Repro** (Sierra Leone demo, Child Programme below the national root):

```bash
B=https://play.im.dhis2.org/dev-2-42/api/tracker
Q='program=IpHINAT79UW&orgUnit=ImspTQPwCqd&pageSize=3'
curl -s -u admin:district "$B/events?$Q&ouMode=DESCENDANTS"                 | jq '.events | length'            # 0
curl -s -u admin:district "$B/events?$Q&orgUnitMode=DESCENDANTS"            | jq '.events | length'            # 3
curl -s -u admin:district "$B/trackedEntities?$Q&ouMode=DESCENDANTS"        | jq '.trackedEntities | length'   # 3
curl -s -u admin:district "$B/trackedEntities?$Q&orgUnitMode=DESCENDANTS"   | jq '.trackedEntities | length'   # 0
curl -s -u admin:district "$B/enrollments?$Q&ouMode=DESCENDANTS"            | jq '.enrollments | length'       # 3
curl -s -u admin:district "$B/enrollments?$Q&orgUnitMode=DESCENDANTS"       | jq '.enrollments | length'       # 0
curl -s -u admin:district "$B/trackedEntities?$Q&ouMode=DESCENDANTS&orgUnitMode=DESCENDANTS" | jq '.trackedEntities | length'  # 0
```

**Expected:** one key, honoured by all three reads, and an unknown key refused with a 400
rather than dropped (entry #98 records the same silent drop on `trackedEntities`).

**Actual:** as annotated above.

**Workaround in this repo:** `dhis2w_client/v4{1,2,3}/tracker.py` sends `orgUnits` +
`orgUnitMode` from `tracked_entities` / `enrollments` and `orgUnit` + `orgUnitMode` from
`events` (`_read_params(org_unit_param=..., ou_mode_param=...)`); the fhir-serve register
and projection reads send `orgUnitMode=ACCESSIBLE`. The three trees are identical here
because 2.41.9.1 accepts the spelling the later releases require.

**Verifier:** `packages/dhis2w-client/tests/test_tracker_read.py` and
`packages/dhis2w-core/tests/tracker/test_tracker_reads.py` assert the keys per read;
`examples/client/tracker_reads.py` reads the root subtree on all three.

---

### 121. `PUT /api/tracker/ownership/transfer` answers `200 "Ownership transferred"` on v41 and 2.42.7 for an organisation unit that does not exist, and on v41 for an invented tracked entity or program

On v41 the endpoint validates the *shape* of every UID it is given and never checks
that any of them resolves. Three invented UIDs draw `200 {"status":"OK",
"message":"Ownership transferred"}`; so does a real tracked entity and program
with an invented organisation unit. `2.42.6`, `2.42.7` and `2.43.1` answer `404 E1005`
for three invented UIDs, but `2.42.7` still answers `200 "Ownership transferred"`
for a real tracked entity and program with an invented organisation unit, where
`2.43.2` and 2.44 answer `404 E1005 "Tracked entity not transferred. Org unit
supplied does not exist."`. A caller on those releases cannot tell a transfer that
happened from one that silently did nothing.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), local stack, `admin:district`.
`2.42.6` (rev `dd8bdbb`) and `2.43.1` (rev `9cbfbf3`) are the contrast cases.

**Status (2026-09-11):** new. Found by the v41 OpenAPI audit and reproduced independently by the v41 tracker batch, which added the mirror case (a real program with an invented entity, `program=IpHINAT79UW&trackedEntity=aaaaaaaaaaa&ou=O6uvpzGd5pu`, also `200`). v41-only: `2.42.6` and `2.43.1` answer `404 E1005` for the same call.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. Three invented UIDs (with `orgUnit=`) answer `404 E1005 "Program with id bbbbbbbbbbb could not be found."`, a real tracked entity and program with an invented organisation unit answer `404 E1005 "Tracked entity not transferred. Org unit supplied does not exist."`, and an invented entity with a real program answers `404 E1005 "TrackedEntity with id aaaaaaaaaaa could not be found."`. The v41 `ou=` spelling draws a Tomcat HTML `400` (#99).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** PARTIAL: the entry is not v41-only, which is why the title and the paragraph above now name 2.42.7. Three invented UIDs answer `404 E1005 "Program with id bbbbbbbbbbb could not be found."` and an invented entity with a real program answers `404 E1005 "TrackedEntity with id aaaaaaaaaaa could not be found."`, but a real tracked entity (`W42DTe00002`, staged for the run) and a real program with an invented organisation unit (`zzzzzzzzzzz`) answer `200 {"status":"OK","message":"Ownership transferred"}` under both `orgUnit=` and `ou=`, and the entity's program owner stays at `H0OkaM4ReRK`. 2.44 refuses the same call with `404 E1005 "Tracked entity not transferred. Org unit supplied does not exist."`; the 2.42.6 reading recorded only the all-invented call.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, now confirmed on every form. With `orgUnit=`, three invented UIDs answer `404 application/json E1005 "Program with id bbbbbbbbbbb could not be found."`, an invented entity with a real program answers `404 E1005 "TrackedEntity with id aaaaaaaaaaa could not be found."`, and a real tracked entity (`W43DTe00002`, staged for the run) with a real program and an invented organisation unit answers `404 E1005 "Tracked entity not transferred. Org unit supplied does not exist."`, owner unchanged at `H0OkaM4ReRK`; 2.43.2 matches 2.44. The v41 `ou=` spelling draws a Tomcat HTML `400` "Required parameter 'orgUnit' is not present." (#99).

**Repro** (read-only in effect — nothing resolves, so no ownership row can move; v41 spells its
organisation-unit parameter `ou`, see #99):

```bash
U=http://localhost:8080

# Three UIDs that exist nowhere:
curl -s -w '\nHTTP %{http_code} %{content_type}\n' -u admin:district -X PUT \
  "$U/api/tracker/ownership/transfer?trackedEntity=aaaaaaaaaaa&program=bbbbbbbbbbb&ou=ccccccccccc"
# 2.41.10 -> HTTP 200 application/json
#            {"httpStatus":"OK","httpStatusCode":200,"status":"OK","message":"Ownership transferred"}
# 2.42.6 / 2.43.1 (with `orgUnit=`) ->
#            HTTP 404 {"status":"ERROR","message":"Program with id bbbbbbbbbbb could not be found.",
#                      "errorCode":"E1005"}

# A real tracked entity and a real program with an invented organisation unit — also 200 on v41:
curl -s -u admin:district -X PUT \
  "$U/api/tracker/ownership/transfer?trackedEntity=w9wDBv99aRt&program=IpHINAT79UW&ou=zzzzzzzzzzz"
# -> {"status":"OK","message":"Ownership transferred"}

# The shape *is* validated, so the silence is not a missing validator:
curl -s -u admin:district -X PUT \
  "$U/api/tracker/ownership/transfer?trackedEntityInstance=x&program=IpHINAT79UW&ou=O6uvpzGd5pu"
# -> 400 "Value 'x' is not valid for parameter trackedEntityInstance. UID must be an alphanumeric
#         string of 11 characters..."
```

**Expected:** a transfer naming an object that does not exist is refused, as it is on `2.42.6` and
`2.43.1` — `404 E1005` naming the first unresolvable object.

**Actual:** `200 "Ownership transferred"` for any well-formed UID, resolved or not. The success
message is indistinguishable from a real transfer.

**Impact:** a v41 caller gets no signal from a transfer that moved nothing — a typo in any of the
three UIDs reads as success. Any migration or reassignment script that trusts the status code
silently under-transfers, and there is no counter in the response to reconcile against.

**Workaround in this repo:** no shipped path transfers ownership. A future caller reads back the
entity's owner after the call rather than trusting the 200, on v41 at least.

**How to know it's fixed:** the first repro answers `404` naming the unresolvable object, as the
later majors already do.

---

## Tracker reads: deleted rows, search and ordering

**Summary.** Tracker reads disagree with each other about soft-deleted rows, scope and order. `includeDeleted` is honoured on collections and ignored on items, attribute search drops soft-deleted entities, a soft-deleted entity blocks deletion of its type while no query shows it, a type no program tracks reads as empty, `unique` attributes are not searched instance-wide and match an entity that does not carry them, `eq` ignores case, nested events come back in an unexplained order with `order=` ignored, and some orderings fail inside DHIS2's SQL. A client cannot list, clean up or page through a register and trust that it saw every row once.

**Versions affected:** 2.41.10 (9 of 12), 2.42.7 (11 of 12), 2.43.2 (10 of 12), 2.44-SNAPSHOT `c48aedc` (9 of 12). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#72](#72-entity-scoped-get-with-a-program-the-entity-is-not-enrolled-in-answers-404-trackedentity-could-not-be-found), [#74](#74-unique-tracked-entity-attributes-are-not-searched-instance-wide-by-apitrackertrackedentities), [#77](#77-a-tracked-entity-is-filterable-by-a-unique-program-attribute-it-does-not-carry-in-attributes), [#89](#89-includedeletedtrue-is-honoured-by-the-tracker-collection-endpoints-and-ignored-by-the-item-endpoints), [#90](#90-attribute-filtered-tracked-entity-search-drops-soft-deleted-entities-even-with-includedeletedtrue-while-uid-addressed-listing-returns-them), [#97](#97-get-apitrackertrackedentities-answers-409-e7145-column-reference-uid-is-ambiguous-when-ordered-by-trackedentity), [#105](#105-a-soft-deleted-tracked-entity-blocks-deletion-of-its-tracked-entity-type-and-no-tracker-query-will-show-the-row-that-is-blocking-it), [#106](#106-get-apitrackertrackedentitiestrackedentitytype-answers-an-empty-page-for-a-type-no-accessible-program-tracks-however-many-entities-of-it-the-instance-holds), [#108](#108-nested-enrollmentsevents-come-back-in-an-order-that-is-neither-the-events-date-nor-its-creation-and-order-is-accepted-and-ignored), [#109](#109-filtertrackedentityattributeeqvalue-on-apitrackertrackedentities-matches-without-regard-to-case-so-eq-is-not-equality), [#115](#115-get-apitrackerenrollments-ordered-by-createdat-or-updatedat-answers-409-column-reference-created-is-ambiguous-on-2419x-and-2426), [#116](#116-2426-and-2427-get-apitrackertrackedentitiestrackedentitytypeincludedeletedtrue-fails-inside-dhis2s-sql-trailing-junk-after-numeric-literal).

### 72. Entity-scoped `GET` with a program the entity is not enrolled in answers 404 "TrackedEntity could not be found"

`GET /api/tracker/trackedEntities/<uid>?program=<uid>` conflates "no such tracked
entity" with "no enrollment in that program". For an existing tracked entity and a
real program the entity simply is not enrolled in, the endpoint answers HTTP 404 with
`E1005` and a message asserting the tracked entity itself could not be found.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: an entity enrolled in `PrAncCare01` answers 200 unscoped and `404 E1005` with `?program=IpHINAT79UW`.

**Status (2026-09-11):** v42/v43-only. On `2.41.10` the entity-scoped `GET` with a program the entity is not enrolled in answers 200 with the full entity body, both for a purpose-built program and for `IpHINAT79UW`. The 404 conflation is the same v42/v43-only difference #106's item-read half records.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, the v42/v43 behaviour. An entity readable unscoped (200) answers `404 E1005 "TrackedEntity with id <uid> could not be found."` with `?program=` naming a program it is not enrolled in, the same body as for a UID that does not exist.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A purpose-built entity enrolled in `PrAncCare01` answers 200 unscoped and with `?program=PrAncCare01`, and `404 E1005 "TrackedEntity with id <uid> could not be found."` with `?program=IpHINAT79UW`, the same body a UID that does not exist gets.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A purpose-built entity enrolled only in `W43TPrg0001` answers 200 unscoped and with `?program=W43TPrg0001`, and `404 E1005 "TrackedEntity with id W43TTe00001 could not be found."` with `?program=IpHINAT79UW` or `?program=PrAncCare01`, byte-for-byte the body a non-existent UID gets.

**Repro:**

```bash
# <te-uid> exists (readable without the program parameter); the program is real.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/<te-uid>?program=<program-not-enrolled-in>'
```

**Expected:** 200 with the entity and an empty `enrollments` array, or an error that
names the actual condition (not enrolled in / no access through that program).

**Actual:** `{"httpStatus":"Not Found","httpStatusCode":404,"status":"ERROR",
"errorCode":"E1005","message":"TrackedEntity with id <te-uid> could not be found."}` -
while the same UID without `program=` returns the entity.

**Impact:** a client probing "is this person enrolled in program X" by entity-scoped
read cannot distinguish a wrong UID from a missing enrollment. Program access control
plausibly motivates hiding the entity, but the message states a falsehood either way.

**Workaround in this repo:** none needed yet; the planned enrollment picker should
probe via the entity read WITHOUT `program=` and inspect the enrollments list
client-side.

**Verifier:** none yet.

---

### 74. Unique tracked entity attributes are not searched instance-wide by `/api/tracker/trackedEntities`

The legacy tracker documentation describes unique attributes as searchable
instance-wide regardless of the requester's org-unit scope. On the current tracker
endpoint, an org-unit-scoped query filtered on a `unique=true` attribute value is
constrained by the scope like any other filter: scoping to a unit (or subtree) that
does not hold the entity returns an empty page even though the value is unique and the
entity exists.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, on a substituted attribute: `ScTeaAUniq1` / `ScProgAaa01` are gone, and the seed's only `unique` attribute (`lZGmxYbs97q`) sits on the tracked entity type as well as the program, so the repro ran against it.

**Status (2026-09-11):** STILL on all three: the `unique` attribute gets no scope exemption — the search is empty under a district `DESCENDANTS` scope and under `orgUnits=<sibling>&orgUnitMode=SELECTED` alike.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A `unique` attribute filter finds the entity unscoped and under `ACCESSIBLE`. Scoped to an unrelated facility (`orgUnits=y77LiPqLMoq`, with or without `orgUnitMode=SELECTED` and `program=`), it answers 200 with an empty page.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A `lZGmxYbs97q` (`unique`) filter finds an entity held in `DiszpKrYNg8` unscoped, under `ACCESSIBLE` and under its own district Bo `DESCENDANTS`, and answers 200 with an empty page under Kenema `DESCENDANTS`, under an unrelated facility (`orgUnits=y77LiPqLMoq`, with or without `orgUnitMode=SELECTED`), and program-scoped under Kenema.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A filter on the seed's `unique` `lZGmxYbs97q` and on a purpose-built program-only `unique` attribute finds an entity owned in Bo unscoped, under `ACCESSIBLE` and under `orgUnits=<Bo>&orgUnitMode=DESCENDANTS`, and answers 200 with an empty page under `orgUnits=<Kenema>&orgUnitMode=DESCENDANTS` and under a Kenema facility with `orgUnitMode=SELECTED` (with `trackedEntityType=` or `program=`).

**Repro:**

```bash
# ScTeaAUniq1 is unique=true; the value belongs to a TE owned elsewhere.
# Unscoped: returns the entity.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&filter=ScTeaAUniq1:eq:SCEN-A-0001'

# Scoped to a facility that does not hold it: empty page, no error.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&filter=ScTeaAUniq1:eq:SCEN-A-0001&orgUnits=DiszpKrYNg8'
```

**Expected:** per the documented unique-attribute semantics, a hit regardless of
org-unit scope (uniqueness makes the value a global identifier), or an explicit
statement that the new endpoint dropped the exemption.

**Actual:** the scope always constrains; the unique filter gets no exemption. Possibly
working-as-intended on the new endpoint, but it inverts the documented behaviour the
identifier use-case depends on.

**Impact:** an identifier lookup ("find the patient holding national ID X") scoped to
the capture org unit misses patients registered elsewhere - the exact case identifier
search exists for. Lookups must broaden the scope deliberately.

**Workaround in this repo:** none shipped yet; the planned identifier-search backend
queries with `ouMode=ACCESSIBLE` (or `ALL` where the user may) rather than the capture
unit's scope.

**Verifier:** none yet.

---

### 77. A tracked entity is filterable by a `unique` program attribute it does not carry in `attributes[]`

`/api/tracker/trackedEntities?trackedEntityType=<uid>&filter=<teaUid>:eq:<value>` happily
filters on a tracked entity attribute the program collects, and returns the matching
entity - whose own `attributes[]` array then does not contain that attribute at all.
The value lives on `enrollments[].attributes[]`, and the endpoint's default projection
omits `enrollments` entirely, so the default answer to "find the person holding national
ID X" is a person who appears not to hold it.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, on a substituted attribute: `ScTeaAUniq1` / `ScProgAaa01` are gone, and the seed's only `unique` attribute (`lZGmxYbs97q`) sits on the tracked entity type as well as the program, so the repro ran against it.

**Status (2026-09-11):** STILL on all three: the entity is returned by a `unique` program attribute its `attributes[]` does not carry. The `2.43.1` run rebuilt the entry's exact shape with a purpose-built program-only `unique` attribute rather than substituting one.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, on a purpose-built program-only `unique` attribute. The type-scoped filter returns the entity, but its `attributes[]` lacks the matched attribute, which appears only under `enrollments[].attributes[]`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, on a purpose-built program-only `unique` attribute. The type-scoped `filter=<attr>:eq:<value>` returns the entity, but its default `attributes[]` carries only the type attribute; the matched value is under `enrollments[].attributes[]` alone. A `program=`-scoped read with the same filter does list the program attribute in `attributes[]`, so the disagreement is specific to the type-scoped answer.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, on a purpose-built program-only `unique` attribute. The type-scoped `filter=W43TTea0001:eq:W43T-UNIQ-0001` returns the entity in the default projection with `attributes[]` holding only the type's `lZGmxYbs97q` and `w75KJ2mc4zz` and no `enrollments` key; the matched value appears only under `enrollments[].attributes[]`. The `program=`-scoped read does fold it into `attributes[]`.

**Repro:**

```bash
# ScTeaAUniq1 is unique=true and is collected by program ScProgAaa01, not by the
# tracked entity type. The filter matches; the returned entity does not carry it.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&filter=ScTeaAUniq1:eq:SCEN-A-0001&ouMode=ACCESSIBLE'
# {"trackedEntities":[{"trackedEntity":"PLoWmEuLJl2", ...,
#   "attributes":[{"attribute":"ScTeaComTx1",...},{"attribute":"ScTeaComPh1",...}]}]}
# No ScTeaAUniq1, and no `enrollments` key at all.

# Asking for the enrollments and their attributes brings the matched value back.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/PLoWmEuLJl2?fields=attributes[attribute,value],enrollments[enrollment,attributes[attribute,value]]'
# enrollments[0].attributes includes {"attribute":"ScTeaAUniq1","value":"SCEN-A-0001"}
```

**Expected:** a search that matched on an attribute returns an entity carrying the value
it matched on - either by folding program-level values into `attributes[]` on a
type-scoped query, or by defaulting the projection to include the enrollments the match
came from.

**Actual:** the two disagree. `attributes[]` is the tracked-entity-type-level set alone,
`enrollments` is absent from the default projection, and the search offers no hint that
the value it matched lives one level down.

**Impact:** any identifier lookup that renders "the person we found" from the default
response drops the identifier that found them, which reads to a user as the wrong person.
A caller has to know to ask for `enrollments[...attributes...]` explicitly, and to fold
the two attribute lists itself.

**Workaround in the dhis2w-fhir pack:** every read in
[`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/register/wire.py) names its `fields`
in full, enrollments and their attributes included, and
`register/projection.py` folds the entity-level and enrollment-level values into one
list deduplicated by attribute and value.

**Verifier:** none yet.

---

### 89. `includeDeleted=true` is honoured by the tracker collection endpoints and ignored by the item endpoints

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three: the three item routes ignore the flag while the sibling collections return `"deleted": true`. On `2.41.10` the item routes answer `404 E1005` with and without the flag.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `GET /api/tracker/events/{uid}`, `/enrollments/{uid}` and `/trackedEntities/{uid}` answer `404 E1005` for soft-deleted rows with and without `includeDeleted=true`. The sibling collections (`events?program=&enrollments=`, `enrollments?program=`, `trackedEntities?program=`) return them with `"deleted": true`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. After a tracker `DELETE` of an entity, `GET /api/tracker/events/{uid}`, `/enrollments/{uid}` and `/trackedEntities/{uid}` answer `404 E1005` with and without `includeDeleted=true`, while `events?program=&enrollments=`, `enrollments?enrollments=` (and `?program=&orgUnits=`) and `trackedEntities?program=&trackedEntities=` return the rows with `"deleted": true`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. After a tracker `DELETE` of an entity (cascading to its enrollment and event), `GET /api/tracker/events/{uid}`, `/enrollments/{uid}` and `/trackedEntities/{uid}` answer `404 E1005` with and without `includeDeleted=true`, while `events?program=&enrollments=`, `enrollments?program=&orgUnits=` and `trackedEntities?program=&orgUnits=` with the flag return each row with `"deleted": true`.

**Repro:**

```bash
EV=W4cEvAnc001   # an event that has been soft-deleted via importStrategy=DELETE

# Item endpoint: the flag has no effect.
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "http://localhost:8080/api/tracker/events/$EV"
# -> 404   E1005 "Event with id ... could not be found."
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "http://localhost:8080/api/tracker/events/$EV?includeDeleted=true"
# -> 404   same answer

# Sibling collection endpoint: the flag works.
curl -s -u admin:district \
  "http://localhost:8080/api/tracker/events?program=PrAncCare01&enrollment=W4cEnAnc001&includeDeleted=true"
# -> the event is present, "deleted": true
```

The same asymmetry holds for `/api/tracker/enrollments/{uid}` and
`/api/tracker/trackedEntities/{uid}`.

**Expected:** `includeDeleted=true` means the same thing on both shapes of the same
resource. A UID-addressed read is the natural way to ask "what happened to this object?".

**Actual:** the item endpoint answers `404 E1005` regardless of the flag; only the
collection endpoint can surface a soft-deleted row.

**Impact:** an auditor or a client reconciling a deletion cannot ask about one object
directly. It has to reconstruct a collection query - which needs `program`, and for events
also trips #67 and #91 - and filter client-side. A client that holds only the UID, which is
the normal case after a delete, has no direct read at all.

**Workaround in the dhis2w-fhir pack:** none in code yet. Recorded in
[the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) as a constraint on how a withdrawn receipt's DHIS2
state can be verified.

**How to know it's fixed:** `GET /api/tracker/events/{uid}?includeDeleted=true` returns the
row with `"deleted": true`.

**Verifier:** none yet.

---

### 90. Attribute-filtered tracked-entity search drops soft-deleted entities even with `includeDeleted=true`, while UID-addressed listing returns them

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three. On `2.42.6` the type-scoped form of the repro cannot run at all because of #116, so the program-scoped form carried it there; `2.41.10` runs the entry's repro verbatim.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `filter=<attribute>:eq:<value>&includeDeleted=true` answers `{"trackedEntities":[]}` for a soft-deleted entity, both type-scoped and program-scoped, while `trackedEntities=<uid>&includeDeleted=true` returns it with `"deleted": true`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, on the program-scoped form. `program=PrAncCare01&filter=w75KJ2mc4zz:eq:<value>&includeDeleted=true` answers `[]` for a soft-deleted entity (under `ACCESSIBLE` and a district `DESCENDANTS` scope) that the same filter found before the delete, while `trackedEntities=<uid>&includeDeleted=true` returns it with `"deleted": true`. The type-scoped form cannot run because of #116 (409 `E7145`), which refuses the type-scoped UID listing with the flag too.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `filter=<attribute>:eq:<value>&includeDeleted=true` answers `{"trackedEntities":[]}` for a soft-deleted entity under `trackedEntityType=` and `program=` scopes (district `DESCENDANTS`) and under `ACCESSIBLE`, on a tracked-entity-type attribute and on a program-only `unique` attribute alike, while `trackedEntities=<uid>&includeDeleted=true` returns it with `"deleted": true` and the same filter on a live entity matches.

**Repro:**

```bash
TE=W4cTeChd001   # a tracked entity that has been soft-deleted

# Search by an attribute value the entity carried.
curl -s -u admin:district -g \
  "http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&filter=w75KJ2mc4zz:eq:Wanjiru&includeDeleted=true"
# -> {"instances":[]}   nothing, even though deleted rows were asked for

# Ask for the very same entity by UID on the very same endpoint.
curl -s -u admin:district \
  "http://localhost:8080/api/tracker/trackedEntities?trackedEntity=$TE&ouMode=ACCESSIBLE&includeDeleted=true"
# -> the entity is returned, "deleted": true
```

**Expected:** one endpoint, one meaning for the flag. If deleted rows are in scope, they are
in scope for the filter too.

**Actual:** the attribute filter is applied to live rows only. `includeDeleted=true` widens
the UID-addressed listing and has no effect on the filtered search.

**Impact:** a deleted person is unfindable by their identifier, including to an auditor who
explicitly asks for deleted rows, yet remains enumerable to anyone who already knows the
UID. Any workflow that answers "was this person ever registered here?" from an identifier
search answers "no" for someone who was.

**Workaround in the dhis2w-fhir pack:** none in code. Recorded in
[the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/) alongside the cascade findings, as one reason
tracked-entity withdrawal is designed but deliberately unscheduled.

**How to know it's fixed:** the filtered search above returns the entity with
`"deleted": true`.

**Verifier:** none yet.

---

### 97. `GET /api/tracker/trackedEntities` answers 409 E7145 `column reference "uid" is ambiguous` when ordered by `trackedEntity`

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`, buildTime
`2026-08-03`), Sierra Leone demo database.

**Status (2026-09-07):** STILL on `2.43.1.0` (local) and on `stable-2-43-1` / `dev-2-43` (`409 E7145`); v43-only: `stable-2-41-9-1`, `dev-2-41`, `stable-2-42-6` and `dev-2-42` answer 200 to `order=trackedEntity:asc`.

**Status (2026-09-11):** v43-only, confirmed: `order=trackedEntity:asc` and `:desc` both answer 200 under `program=` and `trackedEntityType=` on `2.42.6` and `2.41.10`, with no `E7145`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. `order=trackedEntity:asc` and `:desc` answer `200` under both `program=IpHINAT79UW` and `trackedEntityType=nEenWmSyUEp`, with no `E7145`, and the page is sorted by UID in the database's case-insensitive collation. Play `dev` also answers `200`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. `order=trackedEntity:asc` and `:desc` answer ``409 E7145 "ERROR: column reference \"uid\" is ambiguous"``, `createdAt`, `updatedAt` and `enrolledAt` answer 200, and the `trackedEntityType`-scoped read ordered by `trackedEntity` answers 409 as well.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, v43-only. `order=trackedEntity:asc` and `:desc` answer 200 under `program=IpHINAT79UW` and `trackedEntityType=nEenWmSyUEp` on the local stack, sorted in the case-insensitive collation (`a4Bh...`, `a4eS...`; `ZzK...`, `zYL...`); play `stable-2-42-7` also answers 200.

**Repro:**

```bash
B=http://localhost:8080; A=admin:district
Q="program=IpHINAT79UW&orgUnitMode=ACCESSIBLE&pageSize=2&totalPages=false&fields=trackedEntity"

# (a) Ordering by the tracked entity's own identifier fails.
curl -s -m 30 -u $A -w '\nHTTP %{http_code}\n' "$B/api/tracker/trackedEntities?$Q&order=trackedEntity:asc"
# -> HTTP 409
#    {"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR",
#     "message":"Query failed because of a syntax error (SqlState: 42702)",
#     "devMessage":"ERROR: column reference \"uid\" is ambiguous\n  Position: 28",
#     "errorCode":"E7145"}

# (b) Every other order key on the same query answers 200.
curl -s -m 30 -u $A -w '\nHTTP %{http_code}\n' "$B/api/tracker/trackedEntities?$Q&order=createdAt:asc"
# -> HTTP 200 {"pager":{...},"trackedEntities":[{"trackedEntity":"PQfMcpmXeFE"},{"trackedEntity":"vOxUH373fy5"}]}

for KEY in trackedEntity:asc trackedEntity:desc createdAt:asc updatedAt:asc enrolledAt:asc; do
  printf '%-22s ' "$KEY"
  curl -s -m 30 -o /dev/null -w '%{http_code}\n' -u $A "$B/api/tracker/trackedEntities?$Q&order=$KEY"
done
# -> trackedEntity:asc      409
#    trackedEntity:desc     409
#    createdAt:asc          200
#    updatedAt:asc          200
#    enrolledAt:asc         200

# (c) Not caused by the program filter — a trackedEntityType-scoped query fails the same way.
curl -s -m 30 -o /dev/null -w '%{http_code}\n' -u $A \
  "$B/api/tracker/trackedEntities?orgUnitMode=ACCESSIBLE&trackedEntityType=nEenWmSyUEp&pageSize=2&totalPages=false&fields=trackedEntity&order=trackedEntity:asc"
# -> 409
```

**Expected:** `order=trackedEntity:asc` sorts the page by the tracked entity identifier. It is the
one field the endpoint is guaranteed to return, it is the identifier every other tracker endpoint
addresses an entity by, and it is the obvious key for a caller who wants a stable page across runs.

**Actual:** `409 Conflict`, error code `E7145`, PostgreSQL `SqlState 42702` — `column reference
"uid" is ambiguous` at position 28 of the generated SQL. The generated statement joins at least two
tables that each carry a `uid` column and emits an unqualified `order by uid`, so PostgreSQL refuses
to plan it. The failure is in SQL generation, not in request validation: the parameter is accepted,
the query is built, and the database rejects what was built. `trackedEntity:desc` fails identically,
and the failure is independent of whether the query is scoped by `program` or by
`trackedEntityType`. Every other documented order key on the endpoint answers `200` on the same
query, so nothing about the request shape is at fault.

**Impact:** a caller who wants a deterministic page of tracked entities cannot ask for it by
identifier and must pick a temporal key instead. That is a weaker guarantee: two entities created in
the same millisecond have no defined relative order under `createdAt`, so a page is stable in
practice rather than by contract.

**Workaround in the dhis2w-fhir pack:** every tracked-entity read that needs a fixed cohort orders by
`createdAt:asc` instead. The engine's end-to-end tests in
[`packages/dhis2w-fhir-engine/tests/e2e_dhis2/`](https://github.com/winterop-com/dhis2w-fhir/tree/main/packages/dhis2w-fhir-engine/tests/e2e_dhis2/) (see `conftest.py`, `read_seeded_cohort`) and the
matching example [`examples/engine/e2e_measure_from_dhis2.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/examples/engine/e2e_measure_from_dhis2.py) both do so, each with a comment
citing this entry.

**How to know it's fixed:** `order=trackedEntity:asc` on the query in (a) answers `200` with the
page sorted by identifier, and the workaround comments above can name `trackedEntity` again.

---

### 105. A soft-deleted tracked entity blocks deletion of its tracked entity type, and no tracker query will show the row that is blocking it

**What a caller is trying to do.** Remove a tracked entity type after removing the entities of it -
tearing down a demo, a test fixture, or a mis-modelled type.

**Version observed:** DHIS2 2.43.1 (`dhis2/core:2.43.1`, seeded Sierra Leone demo database).

**Status (2026-09-11):** STILL where it matters on all three, and the read behaviour is per-major. For a type a program **does** track, the entry's own "how to know it's fixed" read passes on `2.41.10` and `2.43.1` — `?trackedEntityType=...&orgUnitMode=ALL&includeDeleted=true` returns the tombstone — so the invisibility there belongs to #106 rather than to the flag; on `2.42.6` the same read is refused by #116, so the blocking row is not merely invisible but unqueryable. For a type **no** program tracks, the case where one actually wants the type gone, there is still no read that shows the row on any major (empty type-scoped with the flag, empty for the plural-UID listing, `404 E1005` on the item route). The maintenance half moves on v41: `2.41.10`'s document declares 18 flags on `POST|PUT /api/maintenance/`, including both `softDeletedTrackedEntityRemoval` and `softDeletedTrackedEntityInstanceRemoval`, and both spellings work there — tested one flag at a time on two purpose-built fixtures, each `204` followed by the type deleting `200` — so the query form now has a spelling portable across all three majors. The entry's own `trackedEntityRemoval=true` answers `204` and runs nothing on every major, as does an invented flag name (#126).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. After a tracker `DELETE`, a soft-deleted entity of a type that no program tracks is invisible to `trackedEntityType=...&ouMode=ALL&includeDeleted=true` and to `trackedEntities=<uid>&includeDeleted=true` (both `[]`), and deleting the type answers `409 E4030 "...associated with another object: TrackedEntity"`, which names no entity. For a type a program does track, the flagged type-scoped read returns the tombstone. `/api/maintenance/softDeletedTrackedEntityRemoval` is still declared.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. A data element that only a soft-deleted tracker event still references is refused with `409 E4030 "... associated with another object: TrackerEvent"`, naming an internal class rather than the API's event.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. For a type no program tracks, after a tracker `DELETE` of its one entity, the flagged type-scoped read is refused by #116 (`409 E7145`, `"3679ORDER"`), `trackedEntities=<uid>&ouMode=ALL&includeDeleted=true` with neither `trackedEntityType=` nor `program=` answers `200 []` rather than `E1003` (likely the #106 mechanism), and the item read answers `404 E1005`; deleting the type answers `409 E4030 "...associated with another object: TrackedEntity"`, naming no entity. For a type a program does track, the flagged type-scoped read is likewise a 409, while the program-scoped flagged read returns the tombstone. `/api/maintenance/softDeletedTrackedEntityRemoval` is still declared; the cleanup itself was not run (it is instance-wide).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. For a soft-deleted entity of a type no program tracks, `trackedEntityType=...&orgUnitMode=ALL|ACCESSIBLE&includeDeleted=true` and `trackedEntities=<uid>&includeDeleted=true` answer `[]`, the item route `404 E1005`, and deleting the type answers `409 E4030 "...associated with another object: TrackedEntity"`, naming no entity; once a program tracks the type, the flagged type-scoped read returns the tombstone with `"deleted": true` (the item route stays 404). Deleting a program stage referenced only by soft-deleted events is refused `E4030 "Object could not be deleted because it is associated with another object: TrackerEvent"`, the internal class the 2.44 `c48aedc` line recorded, now on v43 too; in the same `atomicMode=NONE` cleanup a tracked entity attribute with values on soft-deleted enrollments deleted with 200, while the stage, program, type and data element were refused. `/api/maintenance/softDeletedTrackedEntityRemoval` is still declared; it was not run, since it hard-removes every soft-deleted entity on the shared stack.

**Repro.** With a tracked entity type `T` holding one tracked entity `E`:

```bash
# The tracker delete is a SOFT delete: the row stays, flagged.
curl -sf -u admin:district -X POST 'http://localhost:8080/api/tracker?async=false&importStrategy=DELETE' \
  -H 'Content-Type: application/json' -d '{"trackedEntities":[{"trackedEntity":"E"}]}'
# {"status":"OK","stats":{"deleted":1, ...}}

# Nothing reports the row any more - not even with includeDeleted.
curl -sf -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=T&ouMode=ALL&includeDeleted=true'
# {"pager":{...},"trackedEntities":[]}

# But the metadata delete knows it is there.
curl -s -u admin:district -X POST 'http://localhost:8080/api/metadata?importStrategy=DELETE' \
  -H 'Content-Type: application/json' -d '{"trackedEntityTypes":[{"id":"T"}]}'
# E4030  Object could not be deleted because it is associated with another object: TrackedEntity
```

`POST /api/maintenance?trackedEntityRemoval=true` hard-removes the soft-deleted rows, and the type
then deletes.

**Expected.** Either the soft-deleted entity is discoverable - `includeDeleted=true` is exactly the
parameter for it (compare #89, #90) - or `E4030` names the entity that is blocking the delete.

**Actual.** The blocking row is invisible to every read of the collection it belongs to, and the
refusal names only the class of object. An operator holding both answers - "there are no entities"
and "an entity is in the way" - has no query that reconciles them.

**Workaround applied in the dhis2w-fhir pack.** `d2w maintenance cleanup tracked-entities` (`POST
/api/maintenance/softDeletedTrackedEntityRemoval`, the path form every release's OpenAPI
document declares on 2.42.6 and 2.43.1) runs before the metadata delete;
[`examples/cli/registers_many_types.sh`](https://github.com/winterop-com/dhis2w-fhir/blob/main/examples/cli/registers_many_types.sh) does it in its `cleanup` function and says why.

**The query-flag spelling is release-specific, and an unknown flag is a silent no-op
(2026-09-07):** `POST /api/maintenance?<flag>=true` answers 204 (2.41.9.1, 2.42.6.0) or 200
(2.43.1.0) with no body for any flag name, executed or not. The flag that clears the block is
`softDeletedTrackedEntityInstanceRemoval` on `2.41.9.1` and `softDeletedTrackedEntityRemoval` on
`2.42.6.0` and `2.43.1.0`; `trackedEntityRemoval`, the name this entry's repro used, runs nothing on
any of the three. Read `GET /api/openapi/openapi.json?path=/api/maintenance` for the release's own
list before relying on a flag; v41's document declares none of them. On `2.42.6.0` the
`includeDeleted=true` read in the repro is a 409 before it can be empty (#116).

**How to know it's fixed:** the `includeDeleted=true` read above lists `E`, or `E4030` names it.

**The two `/api/maintenance` path forms on the three releases (2026-09-07), recorded here because #105's cleanup depends on them:** `POST /api/maintenance/softDeletedTrackedEntityRemoval` answers 204 on `2.41.9.1` and `2.42.6.0` and 200 on `2.43.1.0`; `POST /api/maintenance/softDeletedTrackedEntityInstanceRemoval` answers 204 on `2.41.9.1` and 404 on the other two. The path form the maintenance plugin uses is therefore declared on every release; whether a 204 on `2.41.9.1` ran anything is not observable from the answer.

**Verifier:** none yet.

---

### 106. `GET /api/tracker/trackedEntities?trackedEntityType=` answers an empty page for a type no accessible program tracks, however many entities of it the instance holds

**What a caller is trying to do.** List the tracked entities of one type. The endpoint takes
`trackedEntityType=` as a scope and refuses a query naming neither a type nor a program (`E1003`), so
naming the type is the documented way to ask.

**Version observed:** DHIS2 2.43.1 (`dhis2/core:2.43.1`, seeded Sierra Leone demo database).

**Status per major (local stacks, 2026-09-07):** the type-scoped list answers an empty page on
`2.41.9.1`, `2.42.6.0` and `2.43.1.0` alike. The item read by UID differs: `2.41.9.1` answers 200
with the entity, `2.42.6.0` and `2.43.1.0` answer `404 E1005`. On `2.42.6.0` the list with
`includeDeleted=true` is a 409 before it can be empty (#116).

**Status (2026-09-11):** the list half is STILL on all three; the item-read half is v42/v43-only. The type-scoped read is empty under `ALL`, `ACCESSIBLE` and a district `DESCENDANTS` scope until a program tracks the type, on every major, and program ownership rather than sharing is the discriminator, tested both ways. On `2.41.10` `GET .../trackedEntities/{uid}` answers 200 before and after the program exists — the same v42/v43-only difference #72 records.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL for both halves. For a type that no program tracks, the item read answers `404 E1005` and the type-scoped list answers `[]` under `ALL` and `ACCESSIBLE`. Creating a program over the type, with no enrollment at all, makes both reads return the entity, and deleting that program empties the list again.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL for both halves. For a type no program tracks, the item read answers `404 E1005` and the type-scoped list `[]` under `ALL`, `ACCESSIBLE` and a district `DESCENDANTS` scope; creating a program over the type, with no enrollment, makes both return the entity, and deleting that program brings back the 404 and the empty page.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL for both halves. A live entity of a publicly shared (`rwrw----`) type that no program tracks reads `404 E1005` by UID and `[]` from the type-scoped list under `ALL`, `ACCESSIBLE` and a district `DESCENDANTS` scope. Creating a program over the type, with no enrollment, makes the item read and all three lists return it; deleting that program brings back the 404 and the empty page.

**Repro.** As the superuser, against a type with public metadata AND data sharing (`rwrw----`):

```bash
# A type nothing enrols, and one entity of it in an org unit in the caller's scope.
curl -sf -u admin:district -X POST 'http://localhost:8080/api/tracker?async=false' \
  -H 'Content-Type: application/json' \
  -d '{"trackedEntities":[{"trackedEntity":"E","trackedEntityType":"T","orgUnit":"DiszpKrYNg8"}]}'
# {"status":"OK","stats":{"created":1, ...}}

curl -sf -u admin:district 'http://localhost:8080/api/tracker/trackedEntities/E'
# 404  E1005  TrackedEntity with id E could not be found.

curl -sf -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=T&ouMode=ALL'
# {"pager":{...},"trackedEntities":[]}

# Now create ANY tracker program over T and enrol one entity in it. Both reads start
# answering - including the entity that is enrolled in nothing.
```

**Expected.** A tracked entity that exists, in an organisation unit the caller may see, of a type the
caller may read, is returned by a read scoped to that type. If program ownership is genuinely
required, the empty page is the wrong shape: `E1003` already exists for "this query cannot be
answered", and silence for "this query was answered and nobody matched".

**Actual.** The page is empty and the item read is a 404, with no error, no warning, and nothing in
the answer to distinguish "the instance holds none" from "the instance holds them and will not tell
you". Sharing is not the discriminator - the seeded types this was compared against carry `rw------`
(no data sharing at all) and answer fine, because a program tracks them.

**Workaround applied in the dhis2w-fhir pack.** A tracked entity type whose register is meant to be readable
gets a tracker program: [`examples/cli/registers_many_types.sh`](https://github.com/winterop-com/dhis2w-fhir/blob/main/examples/cli/registers_many_types.sh) creates one registration
programme per demo type and says why in its section 2.

**How to know it's fixed:** the two reads above answer with `E` before any program exists.

**Verifier:** none yet.

---

### 108. Nested `enrollments[events[...]]` come back in an order that is neither the event's date nor its creation, and `order=` is accepted and ignored

**What a caller is trying to do.** Read one tracked entity's whole record in one request - the
entity, its enrollments, and the events under each - which is the only entity-scoped way to reach
the events at all: `/api/tracker/events` demands a `program` on this major
([#91](#91-get-apitrackerevents-demands-program-unconditionally-on-v43-and-the-singular-enrollment-filter-is-silently-ignored-on-every-major)) and an entity-scoped read naming a programme the entity is not enrolled in answers
`404 E1005` ([#72](#72-entity-scoped-get-with-a-program-the-entity-is-not-enrolled-in-answers-404-trackedentity-could-not-be-found)). The nested read is the shape that avoids both. What it does not carry is
an order, and nothing says so.

**Version observed:** DHIS2 2.43.1 (`dhis2/core:2.43.1`, revision `9cbfbf3`, local seeded stack).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, on three events staged one hour apart in `PsAncVisit1`: the nested `enrollments[events[...]]` order is neither the occurrence order nor the write order, and `order=` is accepted and ignored.

**Status (2026-09-11):** STILL on the two majors it was probed on. Three events staged one hour apart under one enrollment come back from the nested read in an order the payload does not explain and that repeats identically: C(08:00), B(06:00), A(07:00) on `2.43.1` and B(06:00), C(08:00), A(07:00) on `2.41.10` — neither `occurredAt` nor `createdAt` nor a reverse of either on either major. `&order=occurredAt:asc` is accepted at the top level, never reaches the nested collection and changes nothing; `&order=notAField:asc` answers `200` rather than refusing, the same silent swallow of an unknown parameter #98 records. The flat `/api/tracker/events` collection orders correctly for contrast. On `2.42.6` the same fixture comes back A, C, B, so all three majors reproduce it, each with its own stable order: v41 B, C, A; v42 A, C, B; v43 C, B, A. None matches `occurredAt` or `createdAt` in either direction, which is what makes the order the join's rather than a documented one that changed between builds.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Three events written in the order 08:00, 06:00, 07:00 come back from the nested `enrollments[events[...]]` read as 06:00, 08:00, 07:00, which matches neither `occurredAt` nor `createdAt`. `order=occurredAt:asc`, `:desc` and `order=notAField:asc` all answer `200` with that same order, while the flat `/api/tracker/events?...&order=occurredAt:asc` sorts correctly.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** PARTIAL. The nested `enrollments[events[...]]` read answers in reverse creation order: four events created in the order 08:00, 06:00, 07:00, 09:00 come back 09:00, 07:00, 06:00, 08:00 (`createdAt` descending) on every repeat and after an update moves one event's `updatedAt`, so the order is explainable but still not the event's date and still undocumented. `order=occurredAt:asc`, `:desc`, `createdAt:asc` and `order=notAField:asc` all answer `200` with that same order, while the flat `/api/tracker/events?...&order=occurredAt:asc` sorts correctly.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Three events written in the order 08:00, 06:00, 07:00 (about a second apart) come back from the nested `enrollments[events[...]]` read as 07:00, 08:00, 06:00 on every repeat, which is neither `occurredAt` nor `createdAt` in either direction (last-written first, then the other two in write order). `order=occurredAt:asc`, `:desc`, `createdAt:asc` and `notAField:asc` all answer 200 with that order, while the flat `/api/tracker/events?...&order=occurredAt:asc` sorts correctly.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Three events written 08:00, 06:00, 07:00 happened to nest as 06:00, 07:00, 08:00, but three more (09:00, 05:00, 07:30, written in that order with `scheduledAt` set against `occurredAt`) gave 09:00, 05:00, 07:30, 06:00, 07:00, 08:00, which matches neither `occurredAt`, `createdAt` nor `scheduledAt` in either direction and repeats identically. `order=occurredAt:asc`, `:desc`, `createdAt:asc` and `notAField:asc` all answer 200 with that order, while the flat `/api/tracker/events?...&order=occurredAt:asc|desc` sorts correctly. Unlike 2.44 `c48aedc` (`createdAt` descending), v43 has no explainable order.

**Repro** (read-only, `admin:district`; three events of one tracked entity, one hour apart):

```bash
# The nested read. The events come back 07:00, 06:00, 08:00 - and do so on every repeat.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/geghdTobFoE?fields=enrollments%5Bevents%5Bevent,occurredAt,createdAt%5D%5D'
# ckVmcZmRSYZ  occurredAt 07:00  createdAt 2026-08-22T14:39:19.307
# wMd9bJKGydN  occurredAt 06:00  createdAt 2026-08-22T14:39:19.319
# Jb3VgYmqRpD  occurredAt 08:00  createdAt 2026-08-22T14:39:19.291

# `order=` is accepted and changes nothing - and so is an order naming a field that does not exist.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/geghdTobFoE?fields=enrollments%5Bevents%5Bevent,occurredAt%5D%5D&order=occurredAt:asc'
# -> 200, the same 07:00, 06:00, 08:00
curl -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  'http://localhost:8080/api/tracker/trackedEntities/geghdTobFoE?fields=enrollments%5Bevents%5Bevent%5D%5D&order=notAField:asc'
# -> 200

# The flat collection, which does order, for comparison.
curl -s -u admin:district \
  'http://localhost:8080/api/tracker/events?program=PrColdCh001&trackedEntity=geghdTobFoE&order=occurredAt:asc&fields=event,occurredAt'
# -> 06:00, 07:00, 08:00
```

**Expected.** Either the nested collection carries a documented order - the event's own date is the
obvious one, and it is what the flat collection sorts on - or the `order=` the same request already
accepts applies to it. A caller reading a person's record over time is reading a timeline, and a
timeline in an unstated order is a list.

**Actual.** The order matches neither `occurredAt` (07:00, 06:00, 08:00) nor `createdAt` (the
creation order is Jb3, ckV, wMd; the answer is ckV, wMd, Jb3), and it is stable across repeats, so
it is *an* order - just not one the payload explains. `order=` on the request is accepted and does
not reach the nested collection, and an `order=` naming a field that does not exist is accepted too,
which is [#98](#98-get-apitrackertrackedentities-silently-ignores-every-unrecognised-query-parameter-so-the-singular-trackedentity-turns-a-uid-scoped-read-into-an-unscoped-page)'s "unrecognised tracker query parameters are ignored rather than refused"
reaching a parameter that *is* recognised at the top level.

**Impact.** Anything rendering a record over time has to sort client-side after reading the whole
of it, which also means it cannot page the timeline at the source: a "first ten events" read of a
collection in an unstated order is ten arbitrary events.

**Workaround applied in the dhis2w-fhir pack.** The record surface orders the events itself, newest first, by
`occurredAt` and then by the event UID as the tie-break, and pages the ordered result rather than
the answer:
`recorded_entity` in
[`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/history/wire.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/history/wire.py). The tie-break is what makes two
reads of an unchanged record answer the same bytes.

**How to know it's fixed:** the nested read answers in `occurredAt` order, or honours the `order=`
the request already carries, and an `order=` naming a field the collection does not have is refused.

**Verifier:** none yet.

---

### 109. `filter=<trackedEntityAttribute>:eq:<value>` on `/api/tracker/trackedEntities` matches without regard to case, so `eq` is not equality

**What a caller is trying to do.** Filter a register by the value of a tracked entity
attribute, and know from the operator's name what the filter will and will not match.
`eq` is documented as the equality operator, beside `like` for the case-insensitive
substring; a caller reads that pair and concludes that `eq` is exact.

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:43` from Docker Hub, `make dhis2-run DHIS2_VERSION=v43`),
seeded demo database. Login as `admin/district`.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: `filter=cejWyOfXge6:eq:Female` and `:eq:female` answer the same total.

**Status (2026-09-11):** STILL on all three: `Female`, `female` and `FEMALE` return the same total (242 on `2.41.10`).

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `eq:Female`, `eq:female` and `eq:FEMALE` all return 242 locally and 34131 on play, and `eq:wanjiru` matches a stored `Wanjiru`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `filter=cejWyOfXge6:eq:Female`, `eq:female`, `eq:FEMALE` and `eq:fEmAlE` all total 242 locally; play `stable-2-42-7` answers 34131 for both `Female` and `female`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. `filter=cejWyOfXge6:eq:Female`, `:eq:female` and `:eq:FEMALE` all total 242 locally, `Female` and `female` both total 34131 on play `2.43.2`, and `w75KJ2mc4zz:eq:w43tmixedcase` and `:eq:W43TMIXEDCASE` both match a stored `W43TMixedCase`.

**Repro (against any seeded instance):**

```bash
BASE='http://localhost:8080/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&fields=trackedEntity&pageSize=1&totalPages=true'

# The value as the instance stores it.
curl -sf -u admin:district "$BASE&filter=cejWyOfXge6:eq:Female" | python3 -c "import json,sys; print(json.load(sys.stdin)['pager']['total'])"
# 243

# The same value in lower case, which no record holds.
curl -sf -u admin:district "$BASE&filter=cejWyOfXge6:eq:female" | python3 -c "import json,sys; print(json.load(sys.stdin)['pager']['total'])"
# 243
```

**Expected.** `eq` compares the value as stored: `female` matches the records holding
`female` and no others, which on this instance is none. A caller wanting the
case-insensitive comparison asks for it - `like` is right there, and `ilike`-style
behaviour under a name that says `eq` cannot be opted out of.

**Actual.** Both spellings answer 243. The comparison folds case, and no parameter turns
that off, so there is no way to ask this endpoint for the records holding exactly
`Female` and not the ones holding `FEMALE`.

**Why it matters beyond tidiness.** An instance can legitimately hold two option codes
that differ only in case, and a filter that cannot tell them apart cannot answer a
question about either. It also makes the operator's name misleading in exactly the
direction that is hard to notice: a caller tests with the stored spelling, sees the right
answer, and never learns the filter is wider than the name says.

**Workaround applied in the dhis2w-fhir pack:** none in the request - `dhis2w_fhir_serve.register.wire`
sends `eq` as it is. What the workaround shapes is the OTHER backend: the register's value
filter (`d2-attribute`, `dhis2w_fhir_serve.register.filtering`) is answered from the
materialized projection as well as from the instance, so the projection matches the FOLDED
value (`ProjectedNameRow.folded`) to keep the two backends answering the same records. The
declarations - `/metadata`'s search parameter documentation, `/uiconfig`, and
[the dhis2w-fhir `301-serving` page](https://winterop-com.github.io/dhis2w-fhir/301-serving/) - all state that the filter ignores case, and name this entry.

**How to know it's fixed:** the second `curl` above answers `0`.

**Verifier:** none yet.

---

### 115. `GET /api/tracker/enrollments` ordered by `createdAt` or `updatedAt` answers 409 `column reference "created" is ambiguous` on `2.41.9.x` and `2.42.6`

The enrollment read accepts `order=createdAt` and `order=updatedAt` (they are in
the list the 400 for an unknown field names) and then fails inside its own SQL.
The sibling tracked entity read orders by `createdAt` without trouble, and so does
the event read. `2.43.1` answers 200 to all of them.

**Observed on:** `dhis2/core:2.41.9.1` (rev `7a50918`), local stack, Sierra Leone seed; `play.im.dhis2.org/stable-2-41-9-1` (`2.41.9.1`), `/dev-2-41` (`2.41.11-SNAPSHOT` rev `476e0b6`), `/stable-2-42-6` (`2.42.6` rev `dd8bdbb`), `/dev-2-42` (`2.42.7-SNAPSHOT` rev `18f7b70`). Not on `/stable-2-43-1` (`2.43.1` rev `9cbfbf3`).

**Status (2026-09-11):** STILL on `2.41.10` and `2.42.6`, absent on `2.43.1`. `2.41.10` answers `409 {"message":"ERROR: column reference \"created\" is ambiguous\n  Position: 1382"}` for `createdAt` and the same on `"lastupdated"` for `updatedAt`; `2.42.6` answers the identical pair at `Position: 1421`. Both are bare `WebMessage`s with no `errorCode` and no `devMessage`. `dhis2w_fhir_serve.register.wire.ENROLLMENT_POLL_ORDER` keeps ordering the enrollment poll by `enrolledAt` for both majors.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. `GET /api/tracker/enrollments?...&order=createdAt:asc` and `order=updatedAt:asc` answer `200` with a page, under both the `orgUnits`/`orgUnitMode` and the `orgUnit`/`ouMode` spellings; no `column reference "created" is ambiguous`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `GET /api/tracker/enrollments?...&order=createdAt:asc` answers `409 {"message":"ERROR: column reference \"created\" is ambiguous\n  Position: 1409"}` and `updatedAt:asc` the same on `"lastupdated"`, under both the `orgUnit`/`ouMode` and `orgUnits`/`orgUnitMode` spellings and with `program=` alone; still a bare `WebMessage` with no `errorCode`. Play `stable-2-42-7` gives the identical answer; `enrolledAt`, `createdAtClient` and `completedAt` answer 200 and the sibling tracked entity read orders by `createdAt` fine. Position moved from 1421 (2.42.6) to 1409.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, as on `2.43.1`. `GET /api/tracker/enrollments?program=IpHINAT79UW&orgUnit=ImspTQPwCqd&ouMode=DESCENDANTS&order=createdAt:asc` (and `:desc`, `updatedAt:asc`, `:desc`, plus the `orgUnits`/`orgUnitMode` spelling) answers 200 with a page locally and on play `2.43.2`, and a program-scoped read of two purpose-built enrollments sorts correctly by `createdAt` and `updatedAt`.

**Repro:**

```bash
U=https://play.im.dhis2.org/stable-2-42-6
curl -g -s -u admin:district -w '\nHTTP %{http_code}\n' \
  "$U/api/tracker/enrollments?program=IpHINAT79UW&orgUnit=ImspTQPwCqd&ouMode=DESCENDANTS&order=createdAt:asc&pageSize=1"
# -> HTTP 409 {"message":"ERROR: column reference \"created\" is ambiguous\n  Position: 1370"}
# `order=updatedAt:asc` fails the same way; `enrolledAt`, `createdAtClient`, `completedAt` answer 200.
# The scope does not matter: `trackedEntity=<uid>` alone, or `program=` alone, answers the same 409.

curl -g -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "$U/api/tracker/trackedEntities?program=IpHINAT79UW&orgUnits=ImspTQPwCqd&ouMode=DESCENDANTS&order=createdAt:asc&pageSize=1"
# -> 200 (the sibling read is fine)

curl -g -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "https://play.im.dhis2.org/stable-2-43-1/api/tracker/enrollments?program=IpHINAT79UW&orgUnit=ImspTQPwCqd&ouMode=DESCENDANTS&order=createdAt:asc&pageSize=1"
# -> 200
```

**Expected:** 200 with the page ordered by the enrollment's creation time, as `2.43.1` answers.

**Actual:** 409 with a PostgreSQL error from the query DHIS2 built: the enrollment query joins a table that also carries a `created` column and orders by the bare name.

**Impact:** any enrollment poll that pages in creation order. `d2w fhir serve` walks a program's enrollments to find tracked entities whose projection is stale, and `d2w fhir sync` runs the same walk.

**Workaround in the dhis2w-fhir pack:** `dhis2w_fhir_serve.register.wire.ENROLLMENT_POLL_ORDER` orders the enrollment poll by `enrolledAt:asc`, the field every release accepts; the tracked entity poll keeps `createdAt:asc` (`POLL_ORDER`). The enrollment UID is not an order field on any major, so a total immutable order is not available for this read.

**Verifier:** [`packages/dhis2w-fhir-serve/tests/test_projection_sync.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/tests/test_projection_sync.py) asserts the enrollment poll's `order`; `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_115_*` carries the mocked wire shape and the order constants.

**How to know it's fixed:** the first repro answers 200 on a `2.41.x` and a `2.42.x` release; then the enrollment poll may order by `createdAt` again.

---

### 116. `2.42.6` and `2.42.7`: `GET /api/tracker/trackedEntities?trackedEntityType=...&includeDeleted=true` fails inside DHIS2's SQL (`trailing junk after numeric literal`)

A type-scoped tracked entity read that asks for its tombstones fails in the SQL
DHIS2 builds: the type's numeric id is concatenated straight onto the `ORDER`
keyword. The same read scoped by `program=` works, the same read without
`includeDeleted` works, and the item read by UID with the flag works. v41 and
v43 answer 200 to all of them.

**Observed on:** `dhis2/core:2.42.6.0` (rev `dd8bdbb`), local stack, Sierra Leone seed; `play.im.dhis2.org/stable-2-42-6` (`2.42.6`) and `/dev-2-42` (`2.42.7-SNAPSHOT` rev `18f7b70`); `dhis2/core:2.42.7.0` (rev `633b694`, local stack) and `play.im.dhis2.org/stable-2-42-7`, 2026-10-27. Not on `/stable-2-41-9-1`, `/dev-2-41`, `/stable-2-43-1`, `/dev-2-43`.

**Status (2026-09-11):** v42-only, as the entry says. Reproduced verbatim on `2.42.6` including `trailing junk after numeric literal at or near "1903ORDER"`, and a second type gave `"3676ORDER"`, so the number is the type's internal id concatenated with the `ORDER` keyword. The same type-scoped `includeDeleted=true` read answers `200` on `2.41.10` and on `2.43.1`, so the retry-without-`includeDeleted` branch in `dhis2w_fhir_serve` is needed on v42 alone.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** FIXED. `GET /api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&includeDeleted=true&pageSize=1` answers `200` (so does the `orgUnitMode=` spelling); no `trailing junk after numeric literal`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** FIXED, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, and wider than on 2.42.6, which is why the title and Actual now name 2.42.7. `GET /api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&includeDeleted=true` answers `409 "trailing junk after numeric literal at or near \"1721ORDER\""` locally (same with `orgUnitMode=` and with `orgUnits=<district>&orgUnitMode=DESCENDANTS`) and `"1154070ORDER"` on play `stable-2-42-7`; the same read without the flag and the `program=`-scoped read with the flag answer 200. The refusal now carries `"errorCode":"E7145"`, and adding `trackedEntities=<uid>` or `filter=` to the type-scoped read does not avoid it.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, as on `2.43.1`. `trackedEntities?trackedEntityType=nEenWmSyUEp&includeDeleted=true` answers 200 under `ouMode=ACCESSIBLE`, `orgUnitMode=ACCESSIBLE` and a district `DESCENDANTS` scope with `order=createdAt:asc`, locally and on play `2.43.2`, with no `trailing junk after numeric literal`, and the facility-scoped form returns a purpose-built tombstone with `"deleted": true`.

**Repro:**

```bash
U=https://play.im.dhis2.org/stable-2-42-6
curl -g -s -u admin:district -w '\nHTTP %{http_code}\n' \
  "$U/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&includeDeleted=true&pageSize=1&fields=trackedEntity"
# -> HTTP 409 {"message":"Query failed because of a syntax error (SqlState: 42601)",
#              "devMessage":"ERROR: trailing junk after numeric literal at or near \"1903ORDER\"\n  Position: 956"}
# `1903` is the type's internal id; `order=` makes no difference, `ouMode=DESCENDANTS` with `orgUnits=` neither.

curl -g -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "$U/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&pageSize=1&fields=trackedEntity"
# -> 200 (same read, no includeDeleted)
curl -g -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "$U/api/tracker/trackedEntities?program=IpHINAT79UW&ouMode=ACCESSIBLE&includeDeleted=true&pageSize=1&fields=trackedEntity"
# -> 200 (program scope with the flag)
curl -g -s -o /dev/null -w '%{http_code}\n' -u admin:district \
  "https://play.im.dhis2.org/stable-2-43-1/api/tracker/trackedEntities?trackedEntityType=nEenWmSyUEp&ouMode=ACCESSIBLE&includeDeleted=true&pageSize=1&fields=trackedEntity"
# -> 200
```

**Expected:** 200 with deleted entities of the type present as `"deleted": true` rows, as v41 and v43 answer.

**Actual:** 409 with a PostgreSQL syntax error; the flag that makes removals visible to a cursor poll is unusable for a type-scoped read on this release. On 2.42.7 the refusal carries `"errorCode":"E7145"` and is wider: adding `trackedEntities=<uid>` or a `filter=` to the type-scoped read does not avoid it, so on v42 no type-scoped read carries the flag at all; only `program=`-scoped reads and unscoped `trackedEntities=<uid>` reads do.

**Impact:** `d2w fhir sync` and the served projection: the tracked entity poll walks each served type with `includeDeleted=true` so a removed person leaves the projection ([the dhis2w-fhir `design/projection` page](https://winterop-com.github.io/dhis2w-fhir/design/projection/)). On 2.42.6 that read is refused outright.

**Workaround in the dhis2w-fhir pack:** `dhis2w_fhir_serve.register.wire.poll_tracked_entities` recognises this refusal, reads the page again without `includeDeleted`, and marks the page `tombstones_visible=False`; `run_sync` carries that onto `SyncReport.tombstones_visible` and `d2w fhir sync` prints a note, because a removal is then learned only when an enrollment of the person moves (the enrollment poll still carries the flag and answers 200) or when the projection is rebuilt.

**Verifier:** [`packages/dhis2w-fhir-serve/tests/test_projection_sync.py::test_a_refused_tombstone_read_is_retried_without_the_flag_and_reported`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/tests/test_projection_sync.py); `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_116_*`.

**How to know it's fixed:** the first repro answers 200 on a `2.42.x` release; then the retry branch and the report field come out.

---

## Tracker import validation and timestamps

**Summary.** The tracker importer accepts payloads it should question and words its refusals after the wrong object. Events import into a `COMPLETED` enrollment without a warning, an event's contradicting `trackedEntity` is dropped, `CREATE_AND_UPDATE` moves an entity's owning organisation unit, a missing enrollment is reported as a different program, `E1302` and `E1055` name the wrong field or none, a program rule assigns `-Infinity` and the importer refuses its own assignment, and `occurredAt` and `DATETIME` values are zone-less under fields typed `Instant`. A client cannot fix a payload from the refusal, and cannot place an event in time without knowing the server's zone.

**Versions affected:** 2.41.10 (6 of 10), 2.42.7 (8 of 10), 2.43.2 (10 of 10), 2.44-SNAPSHOT `c48aedc` (8 of 10). Not retested or inconclusive: 3 on 2.41.10, 1 on 2.42.7, 2 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#40](#40-v43-e1055-enrollment-error-message-says-categorycombo-but-actually-fires-on-enrollmentcategorycombo), [#62](#62-tracker-occurredat-and-datetime-data-values-are-zone-less-local-timestamps-under-fields-typed-instant), [#68](#68-a-tracker-event-naming-a-non-existent-enrollment-is-reported-as-e1079-different-program-not-as-a-missing-enrollment), [#70](#70-events-import-into-a-completed-enrollment-with-no-error-or-warning), [#71](#71-an-events-trackedentity-is-silently-ignored-when-it-contradicts-the-enrollments-owner), [#73](#73-create_and_update-enrolling-an-existing-tracked-entity-silently-rewrites-the-entitys-owning-org-unit), [#75](#75-e1302-puts-the-value-type---or-nothing-at-all---where-the-data-element-identifier-belongs), [#131](#131-a-program-rule-assigns--infinity-to-a-number-data-element-and-dhis2-then-refuses-its-own-assignment-with-e1302), [#152](#152-tracker-import-error-args-carry-java-tostring-dumps-including-an-internal-database-id-instead-of-identifiers), [#153](#153-a-tracked-entity-payload-whose-enrollment-carries-attributes-and-nested-events-is-refused-e1019-for-an-attribute-the-program-collects).

### 40. v43: `E1055` enrollment error message says `categoryCombo` but actually fires on `enrollmentCategoryCombo`

**Observed on:** DHIS2 `2.43.0` (`dhis2/core:2.43.0.0` from Docker Hub, `make dhis2-run DHIS2_VERSION=v43`). Login as `admin/district`. Discovered while bisecting nightly E2E failures where `tracker_clinic_intake.py` failed after `program_set_enrollment_category_combo.py` mutated the seeded Child Programme.

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL: `E1055` fires on `enrollmentCategoryCombo` (reproduced on a program built for the run, with and without an explicit default attribute option combo) and names `categoryCombo`.

**Status (2026-09-11):** v43-only: `enrollmentCategoryCombo` does not exist on `2.42.6` or `2.41.10` (`400 "Property enrollmentCategoryCombo does not exist on Schema"`), and the same enrollment answers `OK` there with no `E1055`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. On a program with a default `categoryCombo` and `enrollmentCategoryCombo` `idcDPkDtepR`, an enrollment answers `E1055 "Default AttributeOptionCombo is not allowed as Program has non-default CategoryCombo."` with and without an explicit `attributeOptionCombo: HllvX50cXC0`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06):** STILL. With `enrollmentCategoryCombo` `idcDPkDtepR` patched onto `IpHINAT79UW` (restored afterwards), an enrollment answers `E1055 "Default AttributeOptionCombo is not allowed as Program has non-default CategoryCombo."` with and without an explicit `attributeOptionCombo: HllvX50cXC0`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on 2.42.6. `/api/schemas/program` lists only `categoryCombo` and `categoryMappings` among the category properties, and `GET /api/programs/IpHINAT79UW?fields=enrollmentCategoryCombo` answers `200 {}`. A `/api/metadata?importMode=VALIDATE` program payload carrying `enrollmentCategoryCombo` answers `200 OK created 1` with the unknown property silently dropped, where the 2026-09-11 status recorded a `PATCH` refusal (`400 "Property enrollmentCategoryCombo does not exist on Schema"`); the PATCH was not repeated because it targets the shared seeded program.

**Repro (against a v43 instance whose `Child Programme` (`IpHINAT79UW`) has `enrollmentCategoryCombo` set to a non-default CC):**

```bash
# 1. Set a non-default enrollmentCategoryCombo on the program. (Pick any
#    non-default CC UID in your stack; here `slXsKhSM6RA` happens to be
#    "Births services".)
curl -sf -u admin:district -X PATCH 'http://localhost:8080/api/programs/IpHINAT79UW' \
  -H 'Content-Type: application/json-patch+json' \
  -d '[{"op":"add","path":"/enrollmentCategoryCombo","value":{"id":"slXsKhSM6RA"}}]'

# 2. Confirm Program.categoryCombo is still default (it was never touched).
curl -sf -u admin:district 'http://localhost:8080/api/programs/IpHINAT79UW?fields=categoryCombo[id,isDefault],enrollmentCategoryCombo[id,isDefault]'
# {"categoryCombo":{"id":"bjDvmb4bfuf","isDefault":true},
#  "enrollmentCategoryCombo":{"id":"slXsKhSM6RA","isDefault":false}}

# 3. Try a minimal enrollment with no attributeOptionCombo — expects implicit default.
curl -sf -u admin:district -X POST 'http://localhost:8080/api/tracker?async=false' \
  -H 'Content-Type: application/json' \
  -d '{"trackedEntities":[{"trackedEntityType":"nEenWmSyUEp","orgUnit":"Rp268JB6Ne4",
       "enrollments":[{"program":"IpHINAT79UW","orgUnit":"Rp268JB6Ne4",
                       "enrolledAt":"2024-06-01","occurredAt":"2024-06-01","status":"ACTIVE"}]}]}'
# 409 ERROR:
# {"errorReports":[{"message":"Default AttributeOptionCombo is not allowed as
#                              Program has non-default CategoryCombo.",
#                  "errorCode":"E1055","trackerType":"ENROLLMENT",...}]}
```

**Expected:** Either the error message names the actual offending field (`enrollmentCategoryCombo`) so callers can reason about the constraint without bisecting program state, or the constraint matches the message (look at `categoryCombo` instead of `enrollmentCategoryCombo`).

**Actual:** v43's `EnrollmentValidationService` checks `Program.enrollmentCategoryCombo` (a v43-only field added alongside the existing `Program.categoryCombo`) when validating the enrollment's AOC, but the error template wasn't updated — it still names `CategoryCombo`. Reading the message points debug effort at the wrong attribute (`Program.categoryCombo` is the default in the seeded fixtures, so the message is contradictory at face value). Even passing an explicit `attributeOptionCombo: "HllvX50cXC0"` (the default) on the enrollment doesn't satisfy the check — the constraint is "must be non-default-AOC whenever enrollmentCategoryCombo is non-default".

**Impact:** Any v43 caller that mutates `Program.enrollmentCategoryCombo` (a deliberate v43-only feature) and then enrolls without an explicit non-default AOC. In this repo the failure surfaced as cascading test failures — `program_set_enrollment_category_combo.py` left the seeded Child Programme with `enrollmentCategoryCombo=non-default`, breaking every downstream verify-examples enrollment until the program was reset.

**Workaround in this repo:** `examples/client/v43/program_set_enrollment_category_combo.py` now restores the original `enrollmentCategoryCombo` (or the program's default `categoryCombo` when no original was set) in a `finally` block, so the seeded program is left in its pre-mutation state. The misleading error message is documented here so future debugging hops directly to `enrollmentCategoryCombo` instead of chasing `categoryCombo`.

**How to know it's fixed:** Either the `E1055` template is updated to mention `enrollmentCategoryCombo` when that's the field that triggered the check, or the check on `Program.enrollmentCategoryCombo` is removed / aligned with `Program.categoryCombo`.

**Verifier:** None — bug is purely diagnostic (message wording); behaviour itself is consistent.

---

### 62. Tracker `occurredAt` and `DATETIME` data values are zone-less local timestamps under fields typed `Instant`

DHIS2 serves `TrackerEvent.occurredAt` (and the `DATETIME` data values beside it)
as `2025-12-30T00:00:00.000` - a wall-clock string with no `Z` and no offset -
while its OpenAPI types the field as `Instant`. An instant without a zone is not
an instant: two clients in different time zones read the same string as two
different moments, and there is nothing on the wire that says which one is right.

**Observed on:** v42 (`play.im.dhis2.org/dev-2-42`, `2.42.6-SNAPSHOT`, 2026-08-02).
The `Instant` alias is emitted on all of v41/v42/v43, so the same shape holds there.

**Status (2026-09-07):** STILL on all six play channels (`stable-2-41-9-1`, `stable-2-42-6`, `stable-2-43-1` and the `2.41.11` / `2.42.7` / `2.43.2` snapshots), which are the same releases the local stacks pin.

**Status (2026-09-11):** STILL on all three, and wider than the v43-specific grouping implies: `occurredAt`, `createdAt` and a `DATETIME` data value are all zone-less on `2.42.6` and `2.41.10` too, under fields the document types `Instant`. The Index lists the entry with the cross-major ones for that reason.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `occurredAt` reads `2024-08-15T00:00:00.000` and `createdAt` is zone-less too, locally and on play `dev`, under fields typed `Instant` (`oneOf[int64, date-time]`).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, locally and on play `stable-2-42-7`. `GET /api/tracker/events` serves `occurredAt`, `scheduledAt`, `createdAt` and `updatedAt` with no zone (`2025-07-15T00:00:00.000`, `2026-09-11T12:28:06.408`) while the document types `occurredAt` and `createdAt` as `$ref Instant` = `oneOf[int64, date-time]`; an event posted with `occurredAt: 2026-08-19T10:00:00Z` reads back `2026-08-19T10:00:00.000`, the `Z` dropped. The seed has no tracker `DATETIME` data element, and on one created for the run the `DATETIME` value is echoed exactly as sent (`2026-08-19T10:30:00Z` reads back with its `Z`), so the data-value half depends on what the caller wrote rather than being zone-less by construction.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, locally and on play `stable-2-43-2`. `GET /api/tracker/events` serves `occurredAt`, `scheduledAt`, `createdAt` and `updatedAt` with no zone (`2025-07-15T00:00:00.000`, `2026-10-06T08:00:59.256`) while the document types both fields as `$ref Instant` = `oneOf[date-time, int64]`; an event posted with `occurredAt: 2026-08-19T10:00:00Z` reads back `2026-08-19T10:00:00.000`, the `Z` dropped. The document's event schemas are `TrackerTrackerEvent` and `TrackerSingleEvent` (no `TrackerEvent`), and a `DATETIME` data value is echoed exactly as sent (`2026-08-19T10:30:00Z` keeps its `Z`), so the data-value half depends on what the caller wrote, as on 2.42.7.

**Repro:**

```bash
curl -s -u admin:district \
  'https://play.im.dhis2.org/dev-2-42/api/tracker/events?program=VBqh0ynB2wv&pageSize=1&fields=event,occurredAt'
# {"instances":[{"event":"a0a8030c32a","occurredAt":"2025-12-30T00:00:00.000"}]}
```

**Expected:** a field the OpenAPI declares as `Instant` serialises with a zone -
`2025-12-30T00:00:00.000Z` or `2025-12-30T00:00:00.000+02:00` - so the value is
unambiguous, matches `java.time.Instant`, and matches the ISO-8601 instant every
other system means by the word.

**Actual:** the offset is dropped. Callers must guess the server's zone, or assume
one.

**Impact:** the string cannot be used as a FHIR `dateTime` at all. R4 requires an
offset whenever a `dateTime` carries a time
(https://hl7.org/fhir/R4/datatypes.html#dateTime), so feeding the DHIS2 value
straight through fails validation - `fsh-sushi` rejects it with
`Cannot assign string value: 2025-12-30T00:00:00.000. Value does not match element
type: dateTime`. The same applies to every other consumer that types the field
strictly rather than as free text.

**Workaround in the dhis2w-fhir pack:** `zoned_date_time` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/r4/primitives.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/r4/primitives.py) gives the value an offset
whenever it carries a time but none of its own, and is applied to both the example
response's `authored` and its `DATETIME` answers. Which offset comes from the
project: `[generate] timezone` in `fhir.toml` names the IANA zone the instance's
wall-clock readings are taken in, and the offset is resolved against each timestamp
individually, so a DST-observing zone stamps its summer and winter readings
differently. A project that names no zone falls back to `Z`, which asserts UTC -
that is a guess, and the right fix is still upstream. A value that does not match
the R4 primitive after normalising is answered as a string (or, for `authored`,
dropped) with an aggregate note, so a run never emits an invalid literal.

**How to know it's fixed:** `GET /api/tracker/events?fields=occurredAt` returns a
timestamp ending in `Z` or an explicit `+HH:MM` / `-HH:MM` offset.

**Verifier:** none yet.

---

### 68. A tracker event naming a non-existent enrollment is reported as `E1079` "different Program", not as a missing enrollment

`E1079` states that an event's program differs from the program of the enrollment it
names. When the enrollment does not exist at all - because the `trackedEntities`
payload that would have created it was refused earlier in the same import - the same
`E1079` is raised anyway, naming the absent enrollment and asserting a program
mismatch that cannot be true of an object nobody has. It arrives beside `E1313`
("of an Enrollment does not reference a TrackedEntity"), which is equally about
resolution rather than about the reference the payload carries.

**Observed on:** DHIS2 2.42 (`dhis2/core:2.42`, 2026-08-10), 2.42.6-SNAPSHOT
(2026-08-11), and 2.43.1 (revision `9cbfbf3`, 2026-08-11).

**Status per major (local stacks, 2026-09-07):** STILL on all three, in `importMode=VALIDATE` and in a real `CREATE` alike: an event naming an enrollment that never existed draws `E1079` (with `E1313`), never a "missing enrollment" report. `2.43.1.0` renders a third `E1079` wording (the 2.42 capitalisation with a trailing full stop and no comma), so a rollup keying on the message rather than the code counts three renderings.

**Status (2026-09-11):** STILL on all three: `E1079` plus `E1313` in `importMode=VALIDATE` and in a real import alike, `E1081` never fires, and `2.43.1` renders a third `E1079` wording.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An event naming a fabricated enrollment gets `E1313` plus `E1079`, in `importMode=VALIDATE` and in a real import alike, and so does one naming an enrollment whose registration was refused earlier (`E1064`). `E1081` never fires, and the `E1079` wording matches the 2.43.1 rendering (``Event: `<uid>` Program: `IpHINAT79UW` is different from Program defined in Enrollment `<uid>`.``).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An event naming an enrollment whose registration was refused earlier (`E1064` on a taken `lZGmxYbs97q` value) and one naming a fabricated enrollment both draw `E1313` plus `E1079`, in `importMode=VALIDATE` and in a real import alike, and `E1081` never fires. The `E1079` wording is the 2.42.6-SNAPSHOT rendering (``Event: `<uid>`, program: `IpHINAT79UW` is different from program defined in enrollment `<uid>`.``), and its `args` carry Java `toString()` dumps of the event and the program, including the program's internal database id (#152).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An event naming an enrollment whose registration was refused earlier (`E1064` on the taken `lZGmxYbs97q` value `4896148`) and one naming a fabricated enrollment both draw `E1313` plus `E1079`, in `importMode=VALIDATE` and in a real import alike, and `E1081` never fires. The `E1079` wording is the 2.43.1 rendering (``Event: `<uid>` Program: `IpHINAT79UW` is different from Program defined in Enrollment `<uid>`.``); its `args` carry a Java `toString()` of the event and `org.hisp.dhis.program.Program@<hash>` (#152).

**Repro:**

```bash
# Create a tracked entity whose unique attribute value is already taken, so the whole
# entry - and the enrollment nested in it - is refused with E1064.
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE&async=false' -d '{
    "trackedEntities": [{
      "trackedEntity": "TeAaBbCcDd1", "trackedEntityType": "MCPQUTHX1Ze", "orgUnit": "DiszpKrYNg8",
      "attributes": [{"attribute": "lZGmxYbs97q", "value": "<a value another person already holds>"}],
      "enrollments": [{"enrollment": "EnAaBbCcDd1", "program": "IpHINAT79UW",
                       "orgUnit": "DiszpKrYNg8", "enrolledAt": "2026-07-20T09:00:00", "status": "ACTIVE"}]}]}'

# Now post an event of that same program against the enrollment that was never created.
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE&async=false' -d '{
    "events": [{"program": "IpHINAT79UW", "programStage": "A03MvHHogjR", "enrollment": "EnAaBbCcDd1",
                "orgUnit": "DiszpKrYNg8", "occurredAt": "2026-07-21T09:00:00", "status": "COMPLETED"}]}'
```

**Expected:** an error saying the enrollment `EnAaBbCcDd1` does not exist - DHIS2 has
`E1081` ("Enrollment ... could not be found") for exactly that.

**Actual:** `E1079` plus `E1313`. Both describe a relationship between the event and an
enrollment that does not exist. The `E1079` message is worded two ways across the builds
tested, so it is recorded here per version:

- 2.42 (`dhis2/core:2.42`): ``Event: `<uid>` Program: `IpHINAT79UW` is different from
  Program defined in Enrollment `EnAaBbCcDd1` ``
- 2.42.6-SNAPSHOT: ``Event: `<uid>`, program: `IpHINAT79UW` is different from program
  defined in enrollment `<uid>`.`` - a comma after the event UID, lower-case `program`
  and `enrollment`, and a full stop at the end.

**Impact:** the reported cause misdirects. A forwarder rolling rejections up by error
code reports "events reference enrollments of another program", which sends a reader
looking for a cross-program mix-up in the payload builder when the real cause is a
refusal several entries earlier in the same run. This cost a full diagnosis cycle on
`d2w fhir forward`: the 48 `E1079`s of one drain were, every one of them, the stage
events of the 24 registrations `E1064` had refused - verified by matching each
enrollment named in an `E1079` against the enrollments minted by the refused
registrations (24 of 24). The wording is not stable across builds of one major either,
so a rollup keying on the message rather than the code reads one refusal as two.

**Workaround in the dhis2w-fhir pack:** none possible on the read side - the code is what DHIS2
sends. The cause is addressed instead: `d2w fhir generate load-set` answers a `unique`
tracked entity attribute from the minting response's own identity so the `E1064` never
happens (`distinct_unique_value` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/resources/examples/__init__.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/resources/examples/__init__.py)), and
`d2w fhir forward` posts registrations before events so an enrollment exists by the
time its events are read (`FORWARD_TARGET_ORDER` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/conversion/schemas.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/conversion/schemas.py)). The dry run cannot be
addressed that way - `importMode=VALIDATE` writes nothing, so the enrollment is absent
however the run is ordered - so a dry-run rejection carrying only this pair against an
enrollment one of the run's own registrations mints is counted `unverifiable` rather
than `rejected`, with a reason stating the fact rather than the codes (`_is_unverifiable`
in [`packages/dhis2w-fhir/src/dhis2w_fhir/service.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/service.py)). An event naming an enrollment no
registration of the run mints stays a rejection. The other source of a fabricated
enrollment is closed at the same place it was minted: a `$generate` stage response
answers against the pair a spooled registration of its program minted, and mints one
of its own only where no such registration exists (`adopted_tracker_pair` in
[`packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/synthesize.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir-serve/src/dhis2w_fhir_serve/synthesize.py)).

**Also observed with no earlier refusal at all** (2.42.6-SNAPSHOT, 2.43.1 rev
`9cbfbf3`, and 2.43.2-SNAPSHOT rev `94e14ed`, all 2026-08-11): an event naming a
completely fabricated enrollment - the UID never existed, and nothing was refused
before it - draws the same pair, `E1079` asserting a program mismatch against the
absent enrollment plus `E1313`, in both `importMode=VALIDATE` and real import.
`E1081` ("Enrollment ... could not be found") never fires for events on any version
tested. On 2.43.2-SNAPSHOT the wording is character-for-character what the 2.43.1
addendum records - no further drift on that line. So the misdirection is not an
artefact of the cascade: the code says "different program" whenever the enrollment
cannot be resolved, whatever the reason it cannot be.

**Verifier:** none yet.

---

### 70. Events import into a `COMPLETED` enrollment with no error or warning

Completing an enrollment does not close it to new data. A tracker event posted
against an enrollment whose status is `COMPLETED` is accepted in `importMode=VALIDATE`
and in real import alike - `status OK, created 1`, zero warnings - and the event sits
in the completed enrollment afterwards. Nothing in the import report distinguishes
this from an event entering an `ACTIVE` enrollment.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three: `status OK`, `created 1`, `warningReports []` for an event imported into a `COMPLETED` enrollment.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An event posted into an enrollment set to `COMPLETED` answers `status OK`, `created 1` and no warning reports, in VALIDATE and in a real import. It reads back inside the completed enrollment.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. An event posted into an enrollment set to `COMPLETED` answers `200 status OK` with no warning reports in `importMode=VALIDATE` (all stats 0), and `200 OK`, `created: 1`, `warningReports: []` in a real import; it reads back inside the completed enrollment.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An event posted into an enrollment set to `COMPLETED` (staged for the run) answers `200 OK` with no reports in `importMode=VALIDATE` (all stats 0) and `200 OK`, `created: 1`, `warningReports: []` in a real import; it reads back inside the completed enrollment.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An event posted into an enrollment set to `COMPLETED` (staged for the run) answers `200 OK` with no reports in `importMode=VALIDATE` (all stats 0) and `200 OK`, `created: 1`, `warningReports: []` in a real import; it reads back inside the completed enrollment.

**Repro:**

```bash
# Complete an existing enrollment.
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=UPDATE&async=false' -d '{
    "enrollments": [{"enrollment": "<enrollment-uid>", "trackedEntity": "<te-uid>",
                     "program": "PrAncCare01", "orgUnit": "<owner-org-unit>",
                     "enrolledAt": "2026-08-11T09:00:00", "status": "COMPLETED"}]}'

# Post a new event of that program against the now-completed enrollment.
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE&async=false' -d '{
    "events": [{"program": "PrAncCare01", "programStage": "PsAncVisit1",
                "enrollment": "<enrollment-uid>", "orgUnit": "<owner-org-unit>",
                "occurredAt": "2026-08-11T10:00:00", "status": "COMPLETED"}]}'
```

**Expected:** a refusal (the Capture app blocks data entry into completed enrollments,
and the error catalogue has an E1042 family for exactly this) or at minimum a warning
naming the enrollment's status.

**Actual:** `status OK`, `created 1`, no warnings. Evidence: event `b6nuB7ql304`
created inside completed enrollment `BTV5JXb8wgF`.

**Impact:** the API enforces none of the lifecycle the Capture UI implies. Any client
that treats "completed" as "closed" must check the enrollment's status itself before
posting.

**Workaround in this repo:** none yet - a status guard belongs in the planned
pick-an-existing-enrollment flow, which should refuse or warn before capture rather
than rely on DHIS2 to.

**Verifier:** none yet.

---

### 71. An event's `trackedEntity` is silently ignored when it contradicts the enrollment's owner

An event payload carries both `trackedEntity` and `enrollment`. When the two disagree -
the named enrollment belongs to a different tracked entity - DHIS2 raises no
consistency error: the import succeeds and the event is filed under the enrollment's
real owner. The payload's `trackedEntity` field has no effect at all.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three: the contradicting `trackedEntity` is dropped with no warning.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An event whose `trackedEntity` contradicts its enrollment's owner imports `OK`, `created 1` with no warning, in VALIDATE and in a real import. It reads back under the enrollment's real owner.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. An event whose `trackedEntity` contradicts its enrollment's owner answers `200 OK` with no reports in `importMode=VALIDATE` (all stats 0) and `created: 1` with no warning in a real import; it reads back under the enrollment's owner.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An event whose `trackedEntity` (`W42DTe00001`) contradicts its enrollment's owner (`W42DEn00002` of `W42DTe00002`) answers `200 OK` with no reports in `importMode=VALIDATE` (all stats 0) and `created: 1` with no warning in a real import; it reads back with `trackedEntity: W42DTe00002` and only under that entity's `trackedEntity=` listing.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An event whose `trackedEntity` (`W43DTe00001`) contradicts its enrollment's owner (`W43DEn00002` of `W43DTe00002`) answers `200 OK` with no reports in `importMode=VALIDATE` (all stats 0) and `created: 1` with no warning in a real import; it reads back with `trackedEntity: W43DTe00002` and only under that entity's `trackedEntity=` listing.

**Repro:**

```bash
# TE-A and an enrollment that belongs to TE-B (different person, same program).
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE&async=false' -d '{
    "events": [{"program": "IpHINAT79UW", "programStage": "A03MvHHogjR",
                "trackedEntity": "<te-A-uid>", "enrollment": "<enrollment-of-te-B>",
                "orgUnit": "<org-unit>", "occurredAt": "2026-08-11T10:00:00",
                "status": "COMPLETED"}]}'
```

**Expected:** a consistency error - the same import machinery already cross-checks
event program against enrollment program (`E1079`), so the analogous
event-trackedEntity-against-enrollment-owner check is the natural sibling.

**Actual:** `status OK, created 1` in both VALIDATE and import; the event lands under
TE-B. Evidence: event `CkSxOD8w8L0` whose payload named `PQfMcpmXeFE` sits under
enrollment `KgKvDJwSKcD` of `PPyuOWLCNyw`.

**Impact:** a client bug that pairs the wrong enrollment with a patient files clinical
data under another person without any signal. The enrollment UID is the only fact
DHIS2 honours; the tracked-entity field is decoration.

**Workaround in this repo:** the conversion layer mints or resolves the pair together
from one source (a registration receipt), so the two cannot disagree in shipped
payloads. Any future flow accepting externally supplied pairs must verify ownership
itself with an entity-scoped read before forwarding.

**Verifier:** none yet.

---

### 73. `CREATE_AND_UPDATE` enrolling an existing tracked entity silently rewrites the entity's owning org unit

Importing a `trackedEntities` payload that references an EXISTING tracked entity under
`importStrategy=CREATE_AND_UPDATE` - the natural strategy for "enroll this existing
person in another program" - updates more than it enrolls: the tracked entity's owning
`orgUnit` is overwritten with the payload's `orgUnit`. Attributes merge additively
(nothing is wiped), but ownership moves, silently, as a side effect of an enrollment.

**Observed on:** DHIS2 2.43.1 (rev 9cbfbf3, 2026-08-11).

**Status on v43 (`2.43.1.0`, local stack 2026-09-07):** STILL, reproduced on the rebuilt seed with artefacts staged for the run (the UIDs the repro names came from a stack that no longer exists).

**Status (2026-09-11):** STILL on all three: the entity's own `orgUnit` moves, and the enrollments-only workaround still holds.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A `CREATE_AND_UPDATE` `trackedEntities` payload that enrolls an existing entity answers `created 1, updated 1` and moves the entity's root `orgUnit` from `DiszpKrYNg8` to `g8upMTyEZGZ`, leaving the existing program owner and the attributes untouched. The enrollments-only `CREATE` workaround leaves the entity's `orgUnit` alone.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A `CREATE_AND_UPDATE` `trackedEntities` payload that enrolls an existing entity answers `created 1, updated 1` and moves the entity's root `orgUnit` from `H0OkaM4ReRK` to `xt08cuqf1ys`, attributes untouched. The enrollments-only `CREATE` workaround leaves a second entity's `orgUnit` at `H0OkaM4ReRK` (the program owner follows the enrollment to `xt08cuqf1ys` in both cases; neither entity had a prior owner in the program).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A `CREATE_AND_UPDATE` `trackedEntities` payload that enrolls an existing entity answers `created 1, updated 1` and moves the entity's root `orgUnit` from `H0OkaM4ReRK` to `xt08cuqf1ys`, attributes untouched. The enrollments-only `CREATE` workaround leaves a second entity's `orgUnit` at `H0OkaM4ReRK` (the program owner follows the enrollment to `xt08cuqf1ys` in both cases; neither entity had a prior owner in the program).

**Repro:**

```bash
# <te-uid> exists and is owned at org unit A. Enroll it in a program assigned to
# org unit B, with the payload orgUnit set to B (required when A lacks the program).
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE_AND_UPDATE&async=false' -d '{
    "trackedEntities": [{
      "trackedEntity": "<te-uid>", "trackedEntityType": "nEenWmSyUEp", "orgUnit": "<unit-B>",
      "enrollments": [{"enrollment": "<fresh-uid>", "trackedEntity": "<te-uid>",
                       "program": "<program-uid>", "orgUnit": "<unit-B>",
                       "enrolledAt": "2026-08-11T09:00:00", "status": "ACTIVE",
                       "attributes": []}]}]}'

# Read the entity back: its orgUnit now names <unit-B>, not the original owner.
curl -s -u admin:district 'http://localhost:8080/api/tracker/trackedEntities/<te-uid>'
```

**Expected:** the enrollment created and the entity's ownership untouched - ownership
transfer has its own dedicated endpoint
(`PUT /api/tracker/ownership/transfer`) and should not ride an enrollment import.

**Actual:** enrollment created AND the entity's root `orgUnit` rewritten (observed:
`DiszpKrYNg8` to `Rp268JB6Ne4` on TE `PQfMcpmXeFE`).

**Impact:** reusing a registration-shaped payload to enroll an existing person moves
that person's home facility. Combined with #69 (owner-scoped event listings), the
moved ownership then changes which facility's listings show every event of that
person.

**Workaround in this repo:** the planned enroll-existing flow uses an enrollment-only
payload (top-level `enrollments` array, no `trackedEntities` wrapper) under plain
`importStrategy=CREATE`, which creates the enrollment without touching the entity -
verified on the same instance.

**Verifier:** none yet.

---

### 75. `E1302` puts the value type - or nothing at all - where the data element identifier belongs

`E1302` reports an invalid data value, but the slot its message template reserves for
the offending data element holds the wrong thing on every version tested: v42 and v43
interpolate the VALUE TYPE (``DataElement `COORDINATE` is not valid``), and v41
interpolates an empty string (``DataElement `` is not valid``). In neither rendering
does the data element's identifier appear anywhere in the message or in `args`, so the
operator cannot tell which question failed. The sibling `E1303` is well-formed by
comparison - its `args` carry a full `MetadataIdentifier` naming the element.

**Observed on:** DHIS2 2.41.10-SNAPSHOT rev `8606ff8`, 2.42.6-SNAPSHOT, and
2.43.2-SNAPSHOT rev `94e14ed` (play.im.dhis2.org dev instances, 2026-08-11).

**Status per major (local stacks, 2026-09-07):** STILL on all three: `E1302` names the value type (`DataElement 'NUMBER' is not valid: ...`) on `2.42.6.0` and `2.43.1.0`, and an empty identifier (``DataElement `` is not valid``) on `2.41.9.1`. The entry's Malaria data element is absent from the seed; the reruns used seeded INTEGER/NUMBER data elements.

**Status (2026-09-11):** STILL on all three, now in three renderings: `2.41.10` leaves the identifier slot **empty** (``DataElement `` is not valid`), `2.42.6` renders the value type (`NUMBER` / `DATETIME`) and `2.43.1` renders `INTEGER`. `args[0]` carries the value type on every major and the data element UID appears nowhere.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `E1302` renders the value type in the identifier slot (``DataElement `INTEGER` is not valid: ...`` and ``DataElement `NUMBER` ...``), `args[0]` is the value type, and the data element UID appears nowhere.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, unchanged from 2.42.6. In `importMode=VALIDATE` an event with `not a coordinate` on a `COORDINATE` data element answers `409` ``E1302 "DataElement `COORDINATE` is not valid: `Value type is COORDINATE but the value `not a coordinate` is not.`."`` with `args ["COORDINATE", ...]`, and `abc` on a `NUMBER` element answers the same shape with `NUMBER`; the data element UID appears nowhere in the message or `args`. The entry's play UIDs were substituted with data elements and an event program built for the run.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. In `importMode=VALIDATE` an event with `not a coordinate` on a `COORDINATE` data element answers `409` ``E1302 "DataElement `COORDINATE` is not valid: `Value type is COORDINATE but the value `not a coordinate` is not.`."`` with `args ["COORDINATE", ...]`, and `abc` on a `NUMBER` element answers the same shape with `NUMBER`; the data element UID appears nowhere in the message or `args`. The entry's play UIDs were substituted with data elements and an event program built for the run.

**Repro:**

```bash
curl -s -u admin:district -H 'Content-Type: application/json' \
  'http://localhost:8080/api/tracker?importStrategy=CREATE&importMode=VALIDATE&async=false' -d '{
    "events": [{"program": "VBqh0ynB2wv", "programStage": "pTo4uMt3xur",
                "orgUnit": "DiszpKrYNg8", "occurredAt": "2026-07-22T04:00:00",
                "status": "COMPLETED",
                "dataValues": [{"dataElement": "F3ogKBuviRA", "value": "not a coordinate"}]}]}'
```

**Expected:** the message (or at least `args`) names `F3ogKBuviRA`, the data element
whose value failed - the template's own wording promises it: "DataElement `X` is not
valid".

**Actual (2.42/2.43):** `{"message": "DataElement `COORDINATE` is not valid: `Value
type is COORDINATE but the value `not a coordinate` is not.`.", "errorCode": "E1302",
"args": ["COORDINATE", "Value type is COORDINATE but the value `not a coordinate` is
not."]}` - `args[0]` is the value type, not the element.

**Actual (2.41):** the same shape with an empty first slot: ``DataElement `` is not
valid: ...`` - the identifier is absent entirely.

**Impact:** a rejection rollup or an operator reading the import report has no way to
locate the failing question on a form with many data elements of the same value type.

**Workaround in the dhis2w-fhir pack:** none possible on the read side - the message is DHIS2's.
The cause is addressed instead: `$generate` and the examples emitter draw
format-constrained value types (COORDINATE, PHONE_NUMBER, EMAIL, LETTER, USERNAME)
through `seeded_format_constrained_value`, so generated corpora no longer trip `E1302`
at all.

**Verifier:** none yet.

---

### 131. A program rule assigns `-Infinity` to a `NUMBER` data element, and DHIS2 then refuses its own assignment with `E1302`

**What a caller is trying to do.** Import an event of `eBAyeGv0exc` (Inpatient morbidity and
mortality). The payload answers every mandatory question and answers nothing either of the
program's two `ASSIGN` rules computes, which is the one shape `E1307` leaves open.

**Observed on:** DHIS2 `2.43.2-SNAPSHOT` (revision `9d68e60`, `https://play.im.dhis2.org/dev-2-43`,
DHIS 2 Demo - Sierra Leone). Login as `admin/district`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL (local stack; the play fixture rule `tZysl1WgPHF` is no longer in the 2.44 play database). An event-program rule with `condition: true` and ASSIGN `d2:log(0)` to a `NUMBER` data element makes `importMode=VALIDATE` answer ``E1302 "DataElement `NUMBER` is not valid: `Value type is NUMBER but the value `-Infinity` is not.`."``, naming neither the rule nor the element. When the payload itself carries a value for the target element, the answer is instead ``E1307 "Generated by ProgramRule (`W44EPrr0001`) - Unable to assign value to DataElement `W44EDe00004`... calculated value `-Infinity`"``, which does name both.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL (local stack; the play fixture rule `tZysl1WgPHF` answers `404 E1005` on play `stable-2-42-7`). An event-program rule built for the run with `condition: true` and ASSIGN `d2:log(0)` to a `NUMBER` data element makes `importMode=VALIDATE` answer `409` ``E1302 "DataElement `NUMBER` is not valid: `Value type is NUMBER but the value `-Infinity` is not.`."``, naming neither the rule nor the element. When the payload carries a value for the target element the answer is ``E1307 "Generated by ProgramRule (`W42DPrr0001`) - Unable to assign value to DataElement `W42DDe00001`... calculated value `-Infinity`"`` alone, without the `E1302` the 2.43.2-SNAPSHOT observation paired it with, as on 2.44.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL (local stack; the play fixture rule `tZysl1WgPHF` answers `404 E1005` on play `stable-2-43-2`). An event-program rule built for the run with `condition: true` and ASSIGN `d2:log(0)` to a `NUMBER` data element makes `importMode=VALIDATE` answer `409` ``E1302 "DataElement `NUMBER` is not valid: `Value type is NUMBER but the value `-Infinity` is not.`."``, naming neither the rule nor the element. When the payload carries a value for the target element the answer is ``E1307 "Generated by ProgramRule (`W43DPrr0001`) - Unable to assign value to DataElement `W43DDe00001`... calculated value `-Infinity`"`` alone, without the `E1302` the 2.43.2-SNAPSHOT observation paired it with, as on 2.42.7 and 2.44.

**Repro (against the seeded demo database):**

```bash
BASE=https://play.im.dhis2.org/dev-2-43

# `tZysl1WgPHF` ("ZZ PR test 4 - ASSIGN d2:log(0) edge case") fires on `condition: true` and
# assigns to `GieVkTxp4HH` (Height in cm, NUMBER). The payload answers neither it nor `ySU9WWHNoVG`.
curl -s -u admin:district -H 'Content-Type: application/json' \
  -X POST "$BASE/api/tracker?async=false&importMode=VALIDATE" -d '{"events":[{"event":"Ev1aaaaaaa1","program":"eBAyeGv0exc","programStage":"Zj7UnCAulEk","orgUnit":"ABM75Q1UfoP","occurredAt":"2026-08-19","status":"COMPLETED","dataValues":[{"dataElement":"qrur9Dvnyt5","value":"710"},{"dataElement":"eMyVanycQSC","value":"2026-09-14"},{"dataElement":"K6uUAvq500H","value":"A00"},{"dataElement":"msodh3rEMJa","value":"2026-08-24"},{"dataElement":"fWIAEtYVEGk","value":"MODDISCH"}]}]}'
# validationReport.errorReports:
# E1302  DataElement `NUMBER` is not valid: `Value type is NUMBER but the value `-Infinity` is not.`.
```

The same payload with `{"dataElement":"ySU9WWHNoVG","value":"99.2"}` added comes back with `E1307`
*and* the same `E1302`, so the two are independent: `E1307` is about the answer the caller sent and
`E1302` is about the value DHIS2 calculated for itself.

**Expected.** A rule whose expression evaluates to something the target data element's value type
cannot hold is a rule the instance cannot run - and the refusal should say which rule and which data
element, so an administrator can fix the expression. Failing that, the assignment should be skipped
rather than written into the payload the same request then validates.

**Actual.** DHIS2 writes `-Infinity` into the event on its own, validates the event it just modified,
and refuses it. The conflict names neither the rule nor the data element: `DataElement \`NUMBER\``
puts the value type where the identifier belongs (the same shape as #75), and the only clue that the
value came from a program rule rather than from the caller is that the caller never sent one.

**Why it matters beyond tidiness.** Every event of the program is unimportable, and no payload can
avoid it: the rule's condition is the literal `true`, so it fires on every import, and the data
element it targets is one the caller cannot pre-empt - an empty answer is exactly what makes room
for the assignment. A caller reading the conflict has nothing to act on, because the offending value
is not in the payload they sent.

**Workaround applied in the dhis2w-fhir pack:** none is possible on the caller's side. Every example this
toolchain publishes already leaves an assigned question unanswered, which is what `E1307` asks for
(`_computed_answer_text` and `PublishedProgramRule.assigns` in
[`packages/dhis2w-fhir/src/dhis2w_fhir/resources/questionnaires/program_rules.py`](https://github.com/winterop-com/dhis2w-fhir/blob/main/packages/dhis2w-fhir/src/dhis2w_fhir/resources/questionnaires/program_rules.py)), and the run says
out loud which questions those are. The `E1302` that remains is the instance refusing its own
arithmetic.

**How to know it's fixed:** the post above answers with no error reports, or its conflict names
`tZysl1WgPHF` and `GieVkTxp4HH`.

**Verifier:** none yet.

---

### 152. Tracker import error `args` carry Java `toString()` dumps, including an internal database id, instead of identifiers

The `args` array of a tracker error report is meant to carry the values its message names. For
`E1079` and `E1064` it carries the `toString()` of server-side objects: a Lombok dump of the whole
event, the `Program` (on 2.42.7 a pseudo-JSON rendering with the internal primary key and a Java
hash code, on 2.43.2 the bare `org.hisp.dhis.program.Program@<hash>` reference), and a full
`TrackedEntityAttribute{...}` dump with a `TextPattern@<hash>` reference inside. `E1307` on the same
endpoint shows the intended shape: `["<rule uid>","<data element uid>","-Infinity"]`.

**Observed on:** `2.42.7` rev `633b694` and `2.43.2` rev `13927ae` (local stacks,
`importMode=VALIDATE`), 2026-10-27.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 tracker import batch while it ran #68. `E1079 args[1]` carries `"id":"1756"`, the program's database id.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NEW, in a different rendering: `E1079 args[0]` is a `TrackerEvent(...)` dump and `args[1]` is `org.hisp.dhis.program.Program@7d7ded95`; `E1064 args[1]` is still the full `TrackedEntityAttribute{...}` dump.

**Repro:**

```bash
B=http://localhost:8080
# E1079: an event naming an enrollment that does not exist.
curl -s -u admin:district -H 'Content-Type: application/json' \
  "$B/api/tracker?importStrategy=CREATE&importMode=VALIDATE&async=false" \
  -d '{"events":[{"program":"IpHINAT79UW","programStage":"A03MvHHogjR","enrollment":"W42DEn99999","orgUnit":"H0OkaM4ReRK","occurredAt":"2026-07-21T09:00:00","status":"COMPLETED"}]}' \
  | jq -c '.validationReport.errorReports[]|select(.errorCode=="E1079")|.args'
# 2.42.7 -> ["Event(event=..., status=COMPLETED, program=MetadataIdentifier(idScheme=UID, identifier=IpHINAT79UW, attributeValue=null), ...)",
#            "{\"class\":\"class org.hisp.dhis.program.Program\", \"hashCode\":\"364436565\", \"id\":\"1756\", \"uid\":\"IpHINAT79UW\", \"code\":\"null\", \"name\":\"Child Programme\", ...}",
#            "W42DEn99999"]
# 2.43.2 -> ["TrackerEvent(event=..., status=COMPLETED, program=MetadataIdentifier(...), ...)",
#            "org.hisp.dhis.program.Program@7d7ded95", "W43DEn99999"]

# E1064: a registration with a unique attribute value another entity holds.
curl -s -u admin:district -H 'Content-Type: application/json' \
  "$B/api/tracker?importStrategy=CREATE&importMode=VALIDATE&async=false" \
  -d '{"trackedEntities":[{"trackedEntity":"W42DTe00068","trackedEntityType":"nEenWmSyUEp","orgUnit":"H0OkaM4ReRK","attributes":[{"attribute":"lZGmxYbs97q","value":"4896148"}],"enrollments":[{"enrollment":"W42DEn00068","program":"IpHINAT79UW","orgUnit":"H0OkaM4ReRK","enrolledAt":"2026-07-20T09:00:00","status":"ACTIVE"}]}]}' \
  | jq -c '.validationReport.errorReports[]|select(.errorCode=="E1064")|.args'
# ["4896148", "TrackedEntityAttribute{description='null', ..., unique=true, generated=true, pattern='RANDOM(#######)',
#   textPattern=org.hisp.dhis.textpattern.TextPattern@98aadbc9, ...}"]
```

The `4896148` value is held by the seeded entity `bGPzhllaw43` on the Sierra Leone seed; use any
value of `lZGmxYbs97q` that another entity holds.

**Expected:** `args` holds identifiers and values (UIDs, the offending value), as `E1307` does, so a
client can locate the offending object from the report.

**Actual:** `args` holds `toString()` output: object dumps, JVM hash codes, and on 2.42.7 the
program's internal database id.

**Impact:** a client cannot use `args` to point at the object a refusal is about without parsing
Java debug output, which changes between releases; and the internal primary key of a metadata row
leaks into an API response.

**Workaround in this repo:** none.

**How to know it's fixed:** the first `jq` prints `["<event uid>","IpHINAT79UW","W42DEn99999"]` or
similar identifiers only.

---

### 153. A tracked entity payload whose enrollment carries attributes and nested `events` is refused `E1019` for an attribute the program collects

On 2.43.2, a `trackedEntities` payload whose enrollment carries any program attribute and a nested
`events` array is refused with
``E1019 "Only ProgramAttributes are allowed for Enrollment, invalid Attribute: `<attr>=<value>`"``
naming an attribute the program does collect, followed by `E5000` for the event. The same payload
without the nested `events` imports cleanly, and the events then import on their own.

**Observed on:** `2.43.2` rev `13927ae` (local stack, `importMode=VALIDATE`), 2026-10-27, on the
seed's Child Programme `IpHINAT79UW` with its program attribute `w75KJ2mc4zz` (First name), and on a
purpose-built program with a program-only attribute and with a type attribute. Not run on other
releases.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NEW, found by the v43 tracker read batch while it staged fixtures.

**Repro:**

```bash
B=http://localhost:8080
# Refused: E1019 + E5000.
curl -gs -u admin:district -X POST "$B/api/tracker?async=false&importMode=VALIDATE" -H 'Content-Type: application/json' -d '{"trackedEntities":[{"trackedEntity":"W43TTe00006","trackedEntityType":"nEenWmSyUEp","orgUnit":"GvFqTavdpGE",
 "enrollments":[{"enrollment":"W43TEn00006","program":"IpHINAT79UW","orgUnit":"GvFqTavdpGE","enrolledAt":"2026-10-01","occurredAt":"2026-10-01",
   "attributes":[{"attribute":"w75KJ2mc4zz","value":"W43Tnested"}],
   "events":[{"event":"W43TEv00006","programStage":"A03MvHHogjR","orgUnit":"GvFqTavdpGE","occurredAt":"2026-10-02T09:00:00","status":"ACTIVE"}]}]}]}'
# {"status":"ERROR", ...
#  E5000 "event `W43TEv00006` cannot be created because enrollment `W43TEn00006` referenced by it could not be created."
#  E1019 "Only ProgramAttributes are allowed for Enrollment, invalid Attribute: `w75KJ2mc4zz=W43Tnested`."}
# The same payload without the "events" array: {"status":"OK"}.
```

**Expected:** the enrollment's attributes are validated against its program whether or not the
enrollment carries events.

**Actual:** nesting events turns a valid program attribute into `E1019`.

**Impact:** "register, enrol and record the first visit" cannot be one request when the enrollment
carries attributes; the client has to split it into two imports and handle a partial failure
between them.

**Workaround in this repo:** none; a caller has to post the enrollment and its events in separate
imports.

**How to know it's fixed:** the request above answers `{"status":"OK"}` under `importMode=VALIDATE`.

---

## Message conversations

**Summary.** The message conversation endpoints break the conventions of the rest of the API. A create returns the new UID only on the `Location` header, a reply takes a `text/plain` body and stores a JSON body verbatim as the message text, `attachments` needs `{id}` references that the documented body does not declare, and `DELETE` answers 200 and leaves the conversation in place. A client written against the generic create and delete pattern loses the UID, corrupts replies and leaves conversations behind.

**Versions affected:** 2.41.10 (5 of 5), 2.42.7 (5 of 5), 2.43.2 (5 of 5), 2.44-SNAPSHOT `c48aedc` (5 of 5). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#17](#17-post-apimessageconversations-returns-the-new-uid-on-the-location-header-not-in-the-json-envelope), [#18](#18-post-apimessageconversationsuid-takes-textplain-body-send-requires-id-refs-for-attachments), [#18a](#18a-reply-endpoint-stores-the-request-body-verbatim-as-message-text), [#18b](#18b-attachments-on-send-needs-id-refs-not-bare-uid-strings), [#118](#118-delete-apimessageconversationsuid-answers-200-and-leaves-the-conversation-in-place).

### 17. `POST /api/messageConversations` returns the new UID on the `Location` header, not in the JSON envelope

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status per major (local stacks, 2026-09-07):** STILL on all three: the 201 carries the new conversation's UID only on the `Location` header.

**Status (2026-09-11):** STILL on all three: the 201 carries the new conversation's UID only on the `Location` header.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The 201 body is `{"httpStatus":"Created",...,"message":"Message conversation created"}` with no `response`; the UID is only on `Location`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The 201 body is `{"httpStatus":"Created","httpStatusCode":201,"status":"OK","message":"Message conversation created"}` with no `response`; the UID is only on `Location`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The 201 body is `{"httpStatus":"Created","httpStatusCode":201,"status":"OK","message":"Message conversation created"}` with no `response`; the UID is only on `Location`.

**Repro:**

```bash
# Look at a normal create — e.g. /api/dataElements. The envelope carries the new UID:
curl -s -u admin:district -H 'Content-Type: application/json' \
  -d '{"name":"probe","shortName":"p","aggregationType":"SUM","domainType":"AGGREGATE","valueType":"TEXT","categoryCombo":{"id":"bjDvmb4bfuf"}}' \
  'http://localhost:8080/api/dataElements'
# {"httpStatus":"Created","status":"OK","response":{"responseType":"ObjectReport","uid":"aB3dEf5gH7i", ...}}

# Now do the same against /api/messageConversations:
curl -s -i -u admin:district -H 'Content-Type: application/json' \
  -d '{"subject":"probe","text":"body","users":[{"id":"M5zQapPyTZI"}]}' \
  'http://localhost:8080/api/messageConversations'
# HTTP/1.1 201
# Location: http://localhost:8080/api/messageConversations/lQtpMU8ChLW
# {"httpStatus":"Created","httpStatusCode":201,"status":"OK","message":"Message conversation created"}
#
# NOTE: no `response.uid` in the JSON body. The UID is ONLY on the Location header.
```

**Expected:** `POST /api/messageConversations` returns the same
`WebMessage`-with-`ObjectReport` envelope every other create endpoint returns —
with `response.responseType = "ObjectReport"` and `response.uid` populated to
the new conversation's UID. Matches `/api/dataElements`, `/api/indicators`,
every metadata CRUD endpoint, and the documented `WebMessage` schema in the
OpenAPI spec.

**Actual:** The envelope stops at the status block (`httpStatus`, `status`,
`message`) — no `response` key at all. Discovering the new UID requires
parsing the 201 `Location` header. Callers using only the JSON body see
success-without-a-handle and have to do a follow-up list/filter call to
locate the message they just sent.

**Impact:** Every client that tries to look up the newly-sent conversation
after `send()` (to attach tracking metadata, link into a ticketing system,
or simply confirm the write) hits a dead end unless it inspects HTTP
headers too. Most high-level HTTP clients hide header access behind an
extra `raw_response` call, so this invariably surfaces as a "how do I get
the UID back?" question from every new integrator.

**Workaround in this repo:**
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/messaging.py::MessagingAccessor.send`
uses the low-level `_request` path to access response headers, parses the
final path segment of `Location` as the UID, and GETs the conversation
back so the caller receives a typed `MessageConversation` (matches the
ergonomics of `files.upload_document` / `resources.<x>.create`). A
`RuntimeError` fires if DHIS2 returns 201 without a `Location` header —
defensive; haven't seen DHIS2 omit it in practice.

**Expected upstream fix:** project the `ObjectReport` response DHIS2 has
internally (the new conversation IS persisted as an object at that point)
into the `WebMessage.response` field, so the envelope matches the rest of
the create-endpoint family. `/api/messages` has the same shape and
probably the same fix.

**How to know it's fixed:** `response.uid` populated on a 201 from
`POST /api/messageConversations` lets us drop the Location-header parsing
path — `messaging.send` can then mirror `files.upload_document` exactly.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_17_live_verifier`

---

### 18. `POST /api/messageConversations/{uid}` takes `text/plain` body; `send` requires `{id}` refs for attachments

Two wire-shape quirks on DHIS2 v42's messaging surface, related enough to
record together. Both surface on any client hitting `/api/messageConversations*`.

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status (2026-09-11):** STILL on all three; the umbrella holds, both halves reproduce on every major.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Both halves reproduce (#18a, #18b).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Both halves reproduce (#18a, #18b).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Both halves reproduce (#18a, #18b).

---

### 18a. Reply endpoint stores the request body verbatim as message text

**Status per major (local stacks, 2026-09-07):** STILL on all three: a reply posted as `application/json` `{"text":"second"}` is stored with the JSON body as its text.

**Status (2026-09-11):** STILL on all three: a reply posted as `application/json` `{"text":"second"}` is stored verbatim as `"{\"text\":\"second\"}"`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A JSON reply `{"text":"second"}` answers 201 and is stored as `"{\"text\":\"second\"}"`; a `text/plain` reply is stored as sent.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A JSON reply `{"text":"second"}` answers 201 and is stored as `"{\"text\":\"second\"}"`; a `text/plain` reply is stored as sent.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A JSON reply `{"text":"second"}` answers 201 and is stored as `"{\"text\":\"second\"}"`; a `text/plain` reply is stored as sent.

**Repro:**

```bash
# Send a message with DHIS2 admin talking to themselves:
SUBJ_UID=$(curl -s -u admin:district -i -H 'Content-Type: application/json' \
  -d '{"subject":"probe","text":"first","users":[{"id":"M5zQapPyTZI"}]}' \
  'http://localhost:8080/api/messageConversations' \
  | awk '/^[Ll]ocation:/ {print $2}' | tr -d '\r' | awk -F/ '{print $NF}')

# The JSON-object body looks right — it matches every OTHER create endpoint's shape:
curl -s -u admin:district -H 'Content-Type: application/json' \
  -d '{"text":"second"}' \
  "http://localhost:8080/api/messageConversations/$SUBJ_UID"
# 201 Created  -> seems fine

# But what got stored is the raw JSON, not the text:
curl -s -u admin:district \
  "http://localhost:8080/api/messageConversations/$SUBJ_UID?fields=messages[id,text]"
# {"messages":[{"id":"...","text":"first"},{"id":"...","text":"{\"text\":\"second\"}"}]}
#                                                          ^^^ ←  stringified JSON, not "second"

# Plain text body is what DHIS2 actually expects here:
curl -s -u admin:district -H 'Content-Type: text/plain' \
  --data 'third' \
  "http://localhost:8080/api/messageConversations/$SUBJ_UID"
# stored as: {"text":"third"} — correct.
```

**Expected:** `POST /api/messageConversations/{uid}` parses the request
body according to `Content-Type` — JSON for `application/json` (reading
`text` / `attachments` / `internal`), plain text for `text/plain`.
Matches every other POST endpoint on DHIS2.

**Actual:** The handler ignores `Content-Type` and reads the body as a raw
string, storing it verbatim as the new message's `text`. JSON-object
callers end up with `"{\"text\":\"...\"}"` as the literal message.
Callers can't attach fileResources on replies, or set the `internal`
ticket-note flag (two fields documented elsewhere for `Message`).

**Impact:** High-level clients can't round-trip through `Message`
serialization on replies — every reply has to bypass the typed flow and
send raw bytes. Attachments only work at initial `send`.

**Workaround in this repo:**
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/messaging.py::MessagingAccessor.reply`
encodes its `text` argument as UTF-8 bytes and sends `Content-Type: text/plain`.
`attachments=` + `internal=` parameters were dropped from the signature
since they silently no-op — documented in the method docstring.

---

### 18b. `attachments` on `send` needs `{id}` refs, not bare UID strings

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`); the schema
half also on play `2.41.10` / `2.42.7` / `2.43.2`.

**Status per major (local stacks, 2026-09-07):** the quirk is unchanged everywhere (only `{"id": uid}` attachment references work). The refusal of a bare UID is `500` with the Jackson `Cannot construct instance of org.hisp.dhis.fileresource.FileResource` body on `2.41.9.1` and `2.42.6.0`, and `409` on `2.43.1.0`; the clean 409 noted on the 2.43.1 snapshot in June is v43-only. On `2.41.9.1` the OpenAPI document names the create body `MessageConversation` (not `MessageConversationParams`) and ignores `?path=/api/messageConversations`.

**Status (2026-09-11):** STILL on all three, with the status split now covering v41 as well: a bare-UID `attachments[]` answers `500` on `2.41.10` and `2.42.6` and `409` on `2.43.1`. On `2.41.10` the OpenAPI document names the create body `MessageConversation` with 32 properties and no `attachments` at all.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A bare-UID `attachments[]` answers `409` with the Jackson `Cannot construct instance of org.hisp.dhis.fileresource.FileResource` message, `{"id":uid}` answers 201, and `MessageConversationParams` (the create body) still declares no `attachments`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A bare-UID `attachments[]` answers `500` with the Jackson `Cannot construct instance of org.hisp.dhis.fileresource.FileResource` message (500, not the 409 of v43/v44, as on 2.42.6), `{"id":uid}` answers 201, and `MessageConversationParams` (the create body) declares no `attachments`; `MessageConversationInfoParams.attachments` is `array[{id}]`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A bare-UID `attachments[]` answers `409` with the Jackson `Cannot construct instance of org.hisp.dhis.fileresource.FileResource` message (409 as on 2.43.1, against 500 on v41/v42), `{"id":uid}` answers 201, and `MessageConversationParams`, the create body, declares 29 properties and no `attachments`; `MessageConversationInfoParams.attachments` is `array[{id}]` and `Message.attachments` is `array[FileResource]`.

**Repro:**

```bash
# Upload a MESSAGE_ATTACHMENT fileResource first — produces some FR uid:
FR_UID=$(curl -s -u admin:district -F 'file=@/tmp/hello.txt' \
  'http://localhost:8080/api/fileResources?domain=MESSAGE_ATTACHMENT' \
  | python3 -c 'import json,sys;print(json.load(sys.stdin)["response"]["fileResource"]["id"])')

# Bare UID strings in attachments[]:
curl -s -u admin:district -H 'Content-Type: application/json' \
  -d '{"subject":"attach","text":"body","users":[{"id":"M5zQapPyTZI"}],"attachments":["'"$FR_UID"'"]}' \
  'http://localhost:8080/api/messageConversations' \
  -w '\n%{http_code}\n'
# 409 Conflict

# Wrap in {id} refs — works:
curl -s -u admin:district -H 'Content-Type: application/json' \
  -d '{"subject":"attach","text":"body","users":[{"id":"M5zQapPyTZI"}],"attachments":[{"id":"'"$FR_UID"'"}]}' \
  'http://localhost:8080/api/messageConversations' \
  -w '\n%{http_code}\n'
# 201 Created

# The schema the create endpoint names as its request body:
curl -s -u admin:district 'http://localhost:8080/api/openapi/openapi.json?path=/api/messageConversations' \
  | python3 -c "import sys,json;print(sorted(json.load(sys.stdin)['components']['schemas']['MessageConversationParams']['properties']))"
# -> no `attachments` key at all
```

**Expected:** the schema `POST /api/messageConversations/` declares as its request body
documents `attachments` in the shape the handler accepts, so a caller can discover it
without trial and error.

**Actual:** bare UID strings answer `409` with a Jackson bind failure — the shape is refused
loudly, but the message describes the deserialiser, not the contract:

```json
{"httpStatus":"Conflict","httpStatusCode":409,"status":"ERROR","message":"Cannot construct instance of
 `org.hisp.dhis.fileresource.FileResource` (although at least one Creator exists): no String-argument
 constructor/factory method to deserialize from String value ('YkzaqefxPQX') ... (through reference
 chain: org.hisp.dhis.webapi.webdomain.MessageConversation[\"attachments\"]->java.util.HashSet[0])"}
```

Only `{"id": uid}` reference objects work. `MessageConversationParams`, the schema the create
operation names as its request body, has no `attachments` property on local 2.43.1 or play
2.42.7 — so the working shape is undiscoverable from the endpoint's own OpenAPI. Two other
schemas in the same document do describe it, neither of them the request body:
`Message.attachments` is `array[FileResource]` and `MessageConversationInfoParams.attachments`
is `array[{id}]`, the shape the handler actually accepts. On play 2.41.10 only
`MessageConversationInfo` exists, with the same `{id}`-object item shape.

**Workaround in this repo:**
`MessagingAccessor.send` takes `attachments: Sequence[str]` and wraps
each UID as `{"id": uid}` before serialisation. Callers pass plain UID
lists; the accessor handles the wrapping. See `v{41,42,43}/messaging.py`.

**How to know it's fixed:** `MessageConversationParams` declares an `attachments` property in
the `array[{id}]` shape the handler accepts, or the handler accepts the bare-UID array the
sibling `Message` schema describes.

### Impact summary

Both quirks silently fail (or fail with opaque 500s) for any
typed-client that follows the OAS spec or the standard DHIS2 "POST JSON
body" convention. `messaging.send` / `messaging.reply` in
`dhis2w_client` paper over both; upstream callers who hit DHIS2 directly
will need the same two workarounds.

**Expected upstream fix:**
- Reply endpoint should honour `Content-Type` and parse a JSON body with
  `text` / `attachments` / `internal` keys when the header says JSON —
  matches every other DHIS2 POST.
- Attachment schema for `Message.attachments` should either accept bare
  UIDs (matching the OAS type) or the OAS type should be corrected to
  `array[Reference]`.

**How to know it's fixed:**
- `curl -H 'Content-Type: application/json' -d '{"text":"x"}' .../convUid` → stored text is `x`, not `{"text":"x"}`.
- `curl ... -d '{"attachments":["<fr-uid>"]}' .../messageConversations` → 201, not 500.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_18_live_verifier`

---

### 118. `DELETE /api/messageConversations/{uid}` answers 200 and leaves the conversation in place

The item delete on a message conversation is accepted and does nothing. The
route that removes a conversation is the participant delete,
`DELETE /api/messageConversations/{uid}/{userUid}`, which answers a different
envelope and drops the conversation from the user's list, while the object
itself still answers a direct `GET`.

**Observed on:** `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and `dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks, admin/district. Not run on `2.41.9.1`.

**Status (2026-09-11):** STILL on all three: the item `DELETE` answers 200 and changes nothing, the participant route removes the conversation from the user's list, and the object still answers a direct `GET`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. The item `DELETE` answers `200 {"status":"OK"}` and the listing keeps `total: 1`; the participant route answers `{"removed":[uid]}`, the listing drops to 0, and a direct `GET` still answers 200.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. The item `DELETE` answers `200 {"status":"OK"}` and the listing keeps `total: 1`; the participant route answers `{"removed":[uid]}`, the listing drops to 0, and a direct `GET` still answers 200.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. The item `DELETE` answers `200 {"status":"OK"}` and the listing keeps `total: 1`; the participant route answers `{"removed":[uid]}`, the listing drops to 0, and a direct `GET` still answers 200 (two conversations, same result).

**Repro:**

```bash
U=http://localhost:8080; A=admin:district; H='Content-Type: application/json'
ME=$(curl -s -u $A "$U/api/me?fields=id" | python3 -c 'import sys,json; print(json.load(sys.stdin)["id"])')
curl -s -i -u $A -H "$H" -X POST "$U/api/messageConversations" \
  -d "{\"subject\":\"delete probe\",\"text\":\"body\",\"users\":[{\"id\":\"$ME\"}]}" | grep -i '^Location'
# Location: http://localhost:8080/api/messageConversations/<uid>        (#17: the UID is on the header)
CONV=<uid>
curl -s -u $A -X DELETE "$U/api/messageConversations/$CONV" -w '\nHTTP %{http_code}\n'
# -> {"httpStatus":"OK","httpStatusCode":200,"status":"OK"}  HTTP 200
curl -s -u $A "$U/api/messageConversations?filter=id:eq:$CONV&fields=id" | python3 -c 'import sys,json; print(json.load(sys.stdin)["pager"]["total"])'
# -> 1                                                                  (still there)
curl -s -u $A -X DELETE "$U/api/messageConversations/$CONV/$ME" -w '\nHTTP %{http_code}\n'
# -> {"removed":["<uid>"]}  HTTP 200
curl -s -u $A "$U/api/messageConversations?filter=id:eq:$CONV&fields=id" | python3 -c 'import sys,json; print(json.load(sys.stdin)["pager"]["total"])'
# -> 0                                                                  (gone from the list)
curl -s -o /dev/null -w '%{http_code}\n' -u $A "$U/api/messageConversations/$CONV"
# -> 200                                                                (the object survives the participant delete)
```

**Expected:** the item delete removes the conversation, or refuses with a reason; a 200 that changes nothing is the worst of the three.

**Actual:** 200 and no change; only the participant route removes the conversation from the list, and the object still answers a direct read afterwards.

**Impact:** anything that cleans up conversations it created: `MessagingAccessor` callers and the sweep's own tidy-up.

**Workaround in this repo:** none yet; `dhis2w_client.v{41,42,43}.messaging` exposes no delete. A caller that must remove a conversation uses the participant route.

**Verifier:** none yet.

**How to know it's fixed:** the item delete answers 200 and the filtered listing answers `total: 0`.

---

## File resources and documents

**Summary.** `POST /api/documents` refuses multipart uploads with 415, so a binary document needs a file resource first, and file resources cannot be deleted through the API, so a resource orphaned by a failed second step is permanent. Every interrupted upload leaves storage behind that no client can remove.

**Versions affected:** 2.41.10 (2 of 2), 2.42.7 (2 of 2), 2.43.2 (2 of 2), 2.44-SNAPSHOT `c48aedc` (2 of 2). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#16](#16-post-apidocuments-rejects-multipart-uploads-with-415-forcing-a-two-step-upload-flow), [#127](#127-file-resources-cannot-be-deleted-through-the-api-so-an-orphaned-document-resource-is-permanent).

### 16. `POST /api/documents` rejects multipart uploads with 415, forcing a two-step upload flow

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status per major (local stacks, 2026-09-07):** STILL on all three: multipart `POST /api/documents` answers 415, the two-step `fileResources` then `documents` path works.

**Status (2026-09-11):** STILL on all three: multipart `POST /api/documents` answers 415 and the two-step `fileResources` then `documents` path works. `2.41.10` words the refusal `Content type 'multipart/form-data;boundary=...' not supported`, the later majors `Content-Type '...' is not supported`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Multipart `POST /api/documents` answers `415 "Content-Type 'multipart/form-data;boundary=...' is not supported"`; the two-step `fileResources` (202) then `documents` (201) path works and `/data` serves the bytes.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Multipart `POST /api/documents` answers `415 "Content-Type 'multipart/form-data;boundary=...' is not supported"`; the two-step `fileResources` (202) then `documents` (201) path works and `/data` serves the bytes.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Multipart `POST /api/documents` answers `415 "Content-Type 'multipart/form-data;boundary=...' is not supported"`; the two-step `fileResources` (202) then `documents` (201) path works and `/data` serves the bytes.

**Repro:**

```bash
# 1. Naive multipart POST as you'd do for any file upload endpoint:
echo "hello dhis2" > /tmp/hello.txt
curl -s -u admin:district \
  -F 'file=@/tmp/hello.txt' \
  -F 'name=smoke-test' \
  'http://localhost:8080/api/documents' \
  -w '\n%{http_code}  %{content_type}\n'
# {"httpStatus":"Unsupported Media Type",
#  "message":"Content-Type 'multipart/form-data;boundary=...' is not supported"}
# 415  application/json

# 2. The documented OpenAPI spec only lists `application/json` as acceptable,
#    so binary-upload must go through a fileResource first:
curl -s -u admin:district -F 'file=@/tmp/hello.txt' \
  'http://localhost:8080/api/fileResources?domain=DOCUMENT' \
  -w '\n%{http_code}\n'
# {"response":{"fileResource":{"id":"TacExtJuMmW", ...}}}
# 202

# 3. Then create the document pointing at the fileResource uid:
curl -s -u admin:district -H 'Content-Type: application/json' \
  -d '{"name":"smoke-test","url":"TacExtJuMmW","external":false,"attachment":true}' \
  'http://localhost:8080/api/documents' \
  -w '\n%{http_code}\n'
# {"response":{"uid":"RTkjSgLtdI6", ...}}
# 201
```

**Expected:** `POST /api/documents` either (a) accepts `multipart/form-data`
directly — matching `POST /api/fileResources` and `POST /api/staticContent/{key}`
— or (b) documents the two-step flow prominently in the endpoint's OpenAPI
description and the user-facing docs.

**Actual:** The OpenAPI spec silently lists only `application/json` as an
accepted request content-type; callers reasonably assume multipart works by
analogy to `/api/fileResources` and hit a bare 415 with no hint at the
workflow they need to use instead.

**Impact:** Every caller hand-rolls the two-step. There's no affordance on
the wire for discovering this — a multipart POST looks like the right thing
to try given the rest of DHIS2's file-upload surface, and the error message
doesn't mention fileResources.

**Workaround in this repo:**
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/files.py::FilesAccessor.upload_document`
does the two-step automatically — uploads the bytes as a `FileResource` with
`domain=DOCUMENT`, then posts the document JSON with `url=<fileResource.id>`.
Callers see `client.files.upload_document(data, name=...)` and get back a
typed `Document`.

**Expected upstream fix (in order of preference):**

1. Accept multipart on `POST /api/documents` and do the fileResource hop
   server-side — matches the ergonomics of `/api/fileResources` and
   `/api/staticContent/{key}`.
2. If that's not feasible, return a 400 with an `upload via /api/fileResources
   first` hint instead of a bare 415.
3. At minimum, document the two-step in the OpenAPI description on
   `POST /api/documents` so the OAS reader sees the guidance.

**How to know it's fixed:** re-run the naive `curl -F file=...` against
`/api/documents` and see it create a document that `GET /api/documents/{uid}/data`
can then download. No code change needed in this repo if a 2.43+ fix
accepts multipart — `upload_document` can detect multipart support with a
probe later, but the two-step path will keep working indefinitely.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_16_live_verifier`

---

### 127. File resources cannot be deleted through the API, so an orphaned `DOCUMENT` resource is permanent

`/api/fileResources` exposes create and read and no delete.
`DELETE /api/fileResources/{uid}` answers `405`. Because `POST /api/documents`
refuses multipart (#16), every document upload is a two-step flow that creates
a file resource first, and deleting the document afterwards leaves that resource
behind with `assigned: false` and no route to remove it.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks.

**Status (2026-09-11):** new, hit independently by the metadata batch on all three majors. Present on `2.41.10`, `2.42.6` and `2.43.1`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. After the document delete (200) the file resource reads `{"assigned":false,"domain":"DOCUMENT"}`, and `DELETE /api/fileResources/{uid}` answers `405 "Request method 'DELETE' is not supported"`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. After the document delete (200) the file resource reads `{"assigned":false,"domain":"DOCUMENT"}`, and `DELETE /api/fileResources/{uid}` answers `405 "Request method 'DELETE' is not supported"`; a `MESSAGE_ATTACHMENT` resource answers the same 405.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. After the document delete (200) the file resource reads `{"assigned":false,"domain":"DOCUMENT"}`, and `DELETE /api/fileResources/{uid}` answers `405 "Request method 'DELETE' is not supported"`; a `MESSAGE_ATTACHMENT` resource answers the same 405.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district

FR=$(curl -s -u $A -F 'file=@hello.txt' "$U/api/fileResources?domain=DOCUMENT" | jq -r '.response.fileResource.id')
DOC=$(curl -s -u $A -H 'Content-Type: application/json' -X POST "$U/api/documents" \
       -d "{\"name\":\"probe\",\"external\":false,\"url\":\"$FR\"}" | jq -r '.response.uid')
curl -s -o /dev/null -w '%{http_code}\n' -u $A -X DELETE "$U/api/documents/$DOC"        # -> 200
curl -s -u $A "$U/api/fileResources/$FR?fields=id,domain,assigned"
# -> {"id":"HHpUosREARR","domain":"DOCUMENT","assigned":false}     the resource outlived its document
curl -s -o /dev/null -w '%{http_code}\n' -u $A -X DELETE "$U/api/fileResources/$FR"      # -> 405
```

**Expected:** a resource a caller created through the API can be removed through the API, at least
once nothing references it (`assigned: false`).

**Actual:** `405 Method Not Allowed`, on every major. The row and its bytes stay.

**Impact:** any automated flow that uploads documents accumulates unreferenced file resources
permanently — the three stacks in this sweep each finished with two, from one probe apiece, and
nothing short of database access removes them. There is also no listing of unassigned resources to
reconcile against.

**Workaround in this repo:** none possible from the API. Test and probe flows that upload a
document record the orphaned resource UID rather than pretending to clean it up.

**How to know it's fixed:** `DELETE /api/fileResources/{uid}` removes an `assigned: false` resource,
or the document delete cascades to it.

---

## Validation results

**Summary.** `GET /api/validationResults` ignores `fields=*` and `fields=:all`, and serves a result's `period` without its identifier, with a nested `period[...]` selection coming back empty. A client cannot read a persisted validation result with the period it belongs to.

**Versions affected:** 2.42.7 (1 of 2), 2.43.2 (2 of 2), 2.44-SNAPSHOT `c48aedc` (2 of 2). Not seen on 2.41.10. Not retested or inconclusive: 2 on 2.41.10. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#19](#19-get-apivalidationresults-silently-ignores-fields-and-fieldsall), [#145](#145-a-validation-results-period-is-served-without-its-identifier-and-a-nested-period-selection-comes-back-empty).

### 19. `GET /api/validationResults` silently ignores `fields=*` and `fields=:all`

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status per major (local stacks, 2026-09-07):** STILL on all three, once validation results are persisted (`POST /api/dataAnalysis/validationRules` with `persist=true` over the seeded rules and 2025 dates leaves 500 rows): `fields=*` and `fields=:all` return the same default projection as no `fields` at all. Play carries no persisted results, so the entry is not testable there.

**Status (2026-09-11):** INCONCLUSIVE on all three and on every play channel: no instance in the sweep carries persisted validation results (`{"pager":{"total":0}}` everywhere), so the `fields=*` expansion is unobservable. Re-running it needs `POST /api/dataAnalysis/validationRules` with `persist=true` first, as the 2026-09-07 run did.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, and staged for the first time since the entry was written. With 500 results persisted by `POST /api/dataAnalysis/validationRules` (`persist:true`), `fields=*` and `fields=:all` return the default projection with `validationRule: {"id":...}` only, while `validationRule[id,displayName,importance,operator]` expands.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. The persisted results also serve `period` without an identifier (#145).

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. With four results persisted by `POST /api/dataAnalysis/validationRules` (`persist:true`, a W42K rule group only), `fields=*` and `fields=:all` return the default projection with `validationRule: {"id":"W42KVr00001"}` only, while `validationRule[id,displayName,importance,operator]` expands.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. With four results persisted by `POST /api/dataAnalysis/validationRules` (`persist:true`, a W43K rule group only), `fields=*` and `fields=:all` return the default projection with `validationRule: {"id":"W43KVr00001"}` only, while `validationRule[id,displayName,importance,operator]` expands. Play 2.43.2 holds no persisted results.

**Repro:**

```bash
# Make sure some persisted results exist (run any VR analysis with persist=true first).
# Default call returns id-only nested refs:
curl -s -u admin:district \
  'http://localhost:8080/api/validationResults?pageSize=1' \
  | jq '.validationResults[0]'
# {
#   "validationRule": { "id": "WQ9mjcYCFJE" },
#   "organisationUnit": { "id": "NORNordland" },
#   "period": { "id": "202501" },
#   ...
# }

# `fields=*` doesn't expand — still id-only:
curl -s -u admin:district \
  'http://localhost:8080/api/validationResults?pageSize=1&fields=*' \
  | jq '.validationResults[0].validationRule'
# { "id": "WQ9mjcYCFJE" }

# Same for `fields=:all`:
curl -s -u admin:district \
  'http://localhost:8080/api/validationResults?pageSize=1&fields=:all' \
  | jq '.validationResults[0].validationRule'
# { "id": "WQ9mjcYCFJE" }

# Explicit nested selection DOES work:
curl -s -u admin:district \
  'http://localhost:8080/api/validationResults?pageSize=1&fields=id,validationRule[id,displayName,importance,operator],organisationUnit[id,displayName],period[id,displayName],leftsideValue,rightsideValue' \
  | jq '.validationResults[0].validationRule'
# {
#   "id": "WQ9mjcYCFJE",
#   "displayName": "ANC 1st >= ANC 4th",
#   "importance": "HIGH",
#   "operator": "greater_than_or_equal_to"
# }
```

**Expected:** `fields=*` / `fields=:all` expand nested refs the same way
they do on every other metadata endpoint — `validationRule` comes back
with at least `id + displayName`, matching how `/api/dataElements?fields=*`
behaves.

**Actual:** The `/api/validationResults` handler treats `fields=*` and
`fields=:all` as no-ops — nested refs stay at `{id}` alone regardless.
Only an explicit field selector like
`validationRule[id,displayName,importance,operator]` pulls the nested
properties. The underlying rule's `operator` + `importance` also aren't
accessible through any preset — you have to name both inside the nested
selector.

**Impact:** CLI / SDK callers listing violations for display can't rely on
the standard preset shorthand; every tool has to hand-roll the full
nested selector or make a second round-trip to `/api/validationRules/{id}`
just to render a usable table.

**Workaround in this repo:**
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/validation.py::_DEFAULT_RESULT_FIELDS`
is a hard-coded selector sent on every `list_results` / `get_result`
call. Callers that want the thin (id-only) shape for large sweeps pass
`fields="id,validationRule[id],..."` explicitly. The CLI's `validation
result list` table reads `importance` / `operator` via `model_extra`
since `BaseIdentifiableObject` doesn't type those fields.

**Expected upstream fix:**
- `/api/validationResults` should honour the normal `fields` preset
  expansion. `fields=*` expanding `validationRule` to
  `id + displayName + every primitive property` is the behaviour every
  other metadata endpoint exhibits.
- Or DHIS2 could flatten `importance` + `operator` onto the
  `ValidationResult` response directly (like the `/api/dataAnalysis/validationRules`
  path already does), which would also remove the cross-endpoint
  inconsistency we hit in the flat-vs-nested shape divergence.

**How to know it's fixed:**
- `curl 'http://localhost:8080/api/validationResults?fields=*'` returns
  nested refs with at least `displayName` populated.
- `curl 'http://localhost:8080/api/validationResults?fields=:all'`
  returns nested refs with `displayName + operator + importance`.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_19_live_verifier`

---

### 145. A validation result's `period` is served without its identifier, and a nested `period[...]` selection comes back empty

On 2.43.2 and 2.44, `/api/validationResults` serves each result's `period` as
`{periodType, startDate, endDate}` with no `id`, and an explicit
`fields=period[id,displayName]` answers `"period": {}`. #19's repro, written on
2.42, shows `"period": { "id": "202501" }` in the same read, and 2.42.7 still serves it.

**Observed on:** `2.44-SNAPSHOT` rev `c48aedc` (`dhis2/core-dev@sha256:4807b025...`), local stack with
the Sierra Leone seed, 2026-10-06, on 500 results persisted for the probe, and `2.43.2` rev `13927ae`
(local stack), 2026-10-27. Play `dev` (rev `1de7caa`) holds no persisted results, so it could not be
compared there. Not on `2.42.7` (local stack, 2026-10-27).

**Status (2026-10-06):** new, from the DHIS2_ISSUES.md retest of the re-pinned v44 preview.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE on v42. On four persisted results the default projection serves `"period":{"id":"202504"}`, `period[id,displayName]` answers `{"displayName":"202504","id":"202504"}`, and `period[*]` fills; only `period[isoPeriod]` answers `{}` (no such property on 2.42).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, the first confirmation on v43, so the defect is not 2.44-only (2.42.7 serves the `id`). On four persisted results the default projection serves `period` as `{"periodType":"Monthly","endDate":"2025-05-31T00:00:00.000","startDate":"2025-05-01T00:00:00.000"}` with no `id`, and `period[id,displayName]`, `period[id]` and `period[isoPeriod]` each answer `{}`, while `period[periodType,startDate]` fills. Observed on and the paragraph above now name 2.43.2.

**Repro:**

```bash
U=http://localhost:8080
# Persist results first (any rule that fails somewhere in the period).
curl -su admin:district -X POST $U/api/dataAnalysis/validationRules -H 'Content-Type: application/json' \
  -d '{"ou":"ImspTQPwCqd","startDate":"2025-01-01","endDate":"2025-12-31","persist":true}'
curl -su admin:district "$U/api/validationResults?pageSize=1" | jq -c '.validationResults[0].period'
# -> {"periodType":"Monthly","endDate":"2025-09-30T00:00:00.000","startDate":"2025-09-01T00:00:00.000"}
curl -sgu admin:district "$U/api/validationResults?pageSize=1&fields=id,period[id,displayName]" | jq -c '.validationResults[0].period'
# -> {}   (period[id], period[isoPeriod] -> {}; period[periodType,startDate] and period[*] fill)
```

**Expected:** `period` carries its ISO identifier (`"id": "202509"`), as on 2.42, and
`period[id,displayName]` fills both fields.

**Actual:** the default projection has no `id`, and the explicit selection returns an empty object.

**Impact:** a caller cannot name the period of a validation result without rebuilding the ISO
identifier from `periodType` and `startDate`.

**Workaround in this repo:** none yet. `dhis2w_client.v44.validation` selects `period[id,displayName]`
(`_DEFAULT_RESULT_FIELDS`), so on 2.44 `ValidationResult.period.id` is `None` and the period column of
`d2w maintenance validation result list` reads `-`.

**How to know it's fixed:** both reads in the repro carry `"id": "202509"` (or whichever period
the first result falls in).

---

## Apps and App Hub

**Summary.** The App Hub proxy passes App Hub's own shapes and errors through unchanged: `versions[*].created` is an epoch-millis integer and `last_updated` is null, and installing with an app id where a version id belongs draws an opaque proxied 404. A client cannot type the App Hub listing like the rest of the API, or tell a wrong id from a missing app.

**Versions affected:** 2.41.10 (2 of 2), 2.42.7 (2 of 2), 2.43.2 (2 of 2), 2.44-SNAPSHOT `c48aedc` (2 of 2). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#30](#30-apiapphub-returns-versionscreated-as-an-epoch-millis-integer-and-last_updated-as-null), [#46](#46-post-apiapphubversionid-returns-an-opaque-proxied-app-hub-404-when-given-an-app-id-instead-of-a-version-id).

### 30. `/api/appHub` returns `versions[*].created` as an epoch-millis integer, and `last_updated` as null

**Observed on:** DHIS2 `2.43.1` (`dhis2/core`, `make dhis2-run`, rev `9cbfbf3`) and play `2.41.10` / `2.42.7` / `2.43.2`. Every instance reaches the same upstream App Hub, so the payload is byte-identical across majors — this is an apps.dhis2.org shape, not a per-version DHIS2 one.

**Status (2026-09-07):** STILL on `stable-2-42-6` and `dev-2-43` (`versions[*].created` epoch-millis, `last_updated` null); the local stacks reach the App Hub the same way.

**Status (2026-09-11):** STILL on all three and on every play channel: 2633 version entries, `created` an `int`, `last_updated` `None`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. 2670 version entries across 113 apps, `created` an epoch-millis integer and `last_updated` null on every one.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`. 114 apps and 2686 versions, every `last_updated` null.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. 118 apps and 2738 version entries, `created` an epoch-millis integer and `last_updated` null on every one.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. 118 apps and 2738 versions, `created` an epoch-millis integer and `last_updated` null on every one, locally and on play `stable-2-43-2`.

**Repro (against any instance with internet access to apps.dhis2.org):**

```bash
curl -s -m 60 -u admin:district 'http://localhost:8080/api/appHub' | python3 -c "
import sys, json
d = json.load(sys.stdin)
print(json.dumps({k: d[0]['versions'][0].get(k) for k in ('id','version','created','last_updated')}))
types = {}
for app in d:
    for version in app.get('versions', []):
        for key in ('created', 'last_updated'):
            types.setdefault(key, set()).add(type(version.get(key)).__name__)
print({k: sorted(v) for k, v in types.items()})
"
# {"id": "815594f8-3ae2-4eac-859e-81c319437b7e", "version": "0.1.7", "created": 1747820526374, "last_updated": null}
# {'created': ['int'], 'last_updated': ['NoneType']}
```

**Expected:** ISO-8601 strings, matching every other timestamped field DHIS2 emits (`/api/me`'s `lastLogin`, `/api/systemInfo`'s `lastAnalyticsTableSuccess`, etc.), and a populated `last_updated` on a version that has been updated.

**Actual:** `created` is an epoch-millis `number` on all 2603 version entries the App Hub serves. `last_updated` is `null` on all 2603, so a caller gets no modification timestamp at all and the field's wire type is not observable from the payload.

**Impact:** typed clients that declare `created` as `string` break on first contact with a real App Hub payload. Generated OpenAPI clients inherit whatever the spec says; hand-rolled clients guess based on the sibling convention and lose. `last_updated` being uniformly null means an update-currency check has to fall back to comparing version strings.

**Workaround in this repo:** `packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/apps.py` — `AppHubVersion.created` + `AppHubVersion.last_updated` typed as `int | str | None`, which absorbs the epoch-millis integer, an ISO string, and the null.

**How to know it's fixed:** `/api/appHub` emits ISO-8601 strings for `created` and a real timestamp for `last_updated`, matching the rest of the DHIS2 API surface. Our workaround can then be narrowed to `str | None`.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_30_live_verifier`

---

### 46. `POST /api/appHub/{versionId}` returns an opaque proxied App Hub 404 when given an app id instead of a version id

**Observed on:** DHIS2 `2.42.5` (local `http://localhost:8080`, 2026-06-16). Login as `admin/district`.

**Status per major (local stacks, 2026-09-07):** STILL on all three. `2.41.9.1` relays the App Hub's own JSON body (`{"statusCode":404,"error":"Not Found","message":"Not Found"}`) rather than naming the proxied URL, so a caller sees even less than on 2.42.5.

**Status (2026-09-11):** STILL on all three: an app id where a version id belongs draws an opaque proxied App Hub 404. Drift: `2.41.10` does not echo the proxied `apps.dhis2.org/api/v2/appVersions/...` URL that `2.42.6` and `2.43.1` include, so a v41 caller sees even less. On `stable-2-43-1` the request is refused before the proxy (`403 "... requires one Authority from [M_dhis-web-app-management]"`), a channel artefact.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. An app id answers `404 "404 Not Found on GET request for \"https://apps.dhis2.org/api/v2/appVersions/<id>\": ..."`, naming the proxied URL and not the kind of identifier that was wrong.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. An app id (resolvable on `apps.dhis2.org/api/v1/apps/<id>`, 200) answers `404 "404 Not Found on GET request for \"https://apps.dhis2.org/api/v2/appVersions/<id>\": \"{\"statusCode\":404,...}\""`, naming the proxied URL and not the kind of identifier that was wrong.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. An app id answers `404 "404 Not Found on GET request for \"https://apps.dhis2.org/api/v2/appVersions/<id>\": \"{\"statusCode\":404,...}\""`, naming the proxied URL and not the kind of identifier that was wrong.

**Repro:**

```bash
# An App Hub *app* id resolves on the hub's apps endpoint:
curl -s -o /dev/null -w '%{http_code}\n' \
  'https://apps.dhis2.org/api/v1/apps/a29851f9-82a7-4ecd-8b2c-58e0f220bc75'   # 200

# Hand that same app id to the DHIS2 server's install endpoint:
curl -s -u admin:district -X POST \
  'http://localhost:8080/api/appHub/a29851f9-82a7-4ecd-8b2c-58e0f220bc75'
# 404 — DHIS2 proxies a server-side GET to apps.dhis2.org/api/v2/appVersions/{id}, which 404s:
#   "404 Not Found on GET request for
#    \"https://apps.dhis2.org/api/v2/appVersions/a29851f9-82a7-4ecd-8b2c-58e0f220bc75\""

# The correct install target is a *version* id (one of the app's versions):
curl -s -u admin:district -X POST \
  'http://localhost:8080/api/appHub/4916b8e4-0bab-4deb-a684-9fd6a0511088'     # installs "Modeling" v6.2.0
```

**Expected:** a 400 / 404 that names the problem ("not an App Hub version id" / "no such appVersion") so the caller knows they passed the wrong *kind* of id.

**Actual:** DHIS2 forwards the id verbatim into a server-side GET to `apps.dhis2.org/api/v2/appVersions/{id}` and surfaces the upstream's bare 404. The error text points at an `apps.dhis2.org` URL the caller never typed — it reads as "our client is hitting App Hub directly" rather than "you passed an app id where a version id was required". App ids and version ids are both bare UUIDs, so they are trivially confused.

**Impact:** `d2w apps add <app-id>` fails with an opaque proxied 404, with no hint that the id was an app id rather than a version id.

**Workaround in this repo:** `d2w apps add` (and `apps_install_from_hub`) resolve the id against the configured catalog before installing — `_resolve_install_target` in `packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/apps/service.py` accepts either a version id (installs as-is) or an app id (resolves to the app's latest version), and raises a clear `InstallTargetError` when the id matches neither. Manual fallback: `d2w apps hub-list` for a version id, or read the app's `versions[].id` from `apps.dhis2.org/api/v1/apps/{appId}`.

**How to know it's fixed:** `POST /api/appHub/{appId}` (app id, not version id) returns a clear 400/404 naming the id-kind mismatch instead of a proxied apps.dhis2.org 404.

**Verifier:** none yet.

---

## Login page and branding

**Summary.** Login page customisation is spread over setting keys that mix prefixed and unprefixed names, an uploaded logo is ignored until a separate flag is set, and the login app leaves `html` transparent so browser zoom exposes the background. An administrator branding an instance through the API gets success responses and an unchanged login page.

**Versions affected:** 2.41.10 (2 of 3), 2.42.7 (3 of 3), 2.43.2 (3 of 3), 2.44-SNAPSHOT `c48aedc` (3 of 3). Not retested or inconclusive: 1 on 2.41.10. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#10](#10-login-page-system-setting-keys-are-a-mix-of-prefixed-and-unprefixed), [#11](#11-post-apistaticcontentlogo_front-succeeds-but-dhis2-keeps-serving-the-built-in-default-until-keyusecustomlogofronttrue-is-also-set), [#12](#12-dhis2-login-app-leaves-html-transparent-so-browser-zoom--100-exposes-the-browsers-background-below-the-page).

### 10. Login-page system-setting keys are a mix of prefixed and unprefixed

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status on v41 (`2.41.8.1`, local stack 2026-05-15):** still present, rejection code drifted from 404 to 409. `POST /api/systemSettings/applicationIntroduction` now returns `409 "Key is not supported: applicationIntroduction"` on v41; v42/v43 still return `404 "Setting does not exist: applicationIntroduction" E1005`. Either response confirms the loginConfig field name is not a writeable system-settings key. The hardcoded translation in `dhis2w_client.v{41,42,43}.customize` + `infra/login-customization/preset.json` stays.

**Status per major (local stacks, 2026-09-07):** STILL on all three: four of the five login-page field names refuse as system-setting keys (`409 "Key is not supported"` on `2.41.9.1`, `404 E1005` on `2.42.6.0` and `2.43.1.0`). On `2.42.6.0` and `2.43.1.0` the `GET /api/systemSettings` listing no longer includes `applicationTitle`, `keyStyle` or `keyUseCustomLogoFront`, though each key still answers `GET` and `POST` individually.

**Status (2026-09-11):** STILL on all three for the read half. The refusal shape is per-major: `2.41.10` answers `409 {"httpStatus":"Conflict","message":"Key is not supported: <name>"}` with **no `errorCode`**, where `2.42.6` and `2.43.1` answer `404 E1005 "Setting does not exist: <name>"` — a caller keying off `E1005` to detect an unsupported setting reads nothing on v41. Only `stable-2-43-1` could not exercise the write half, whose admin is refused `403 "Access is denied, requires one Authority from [F_SYSTEM_SETTING]"`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Only `applicationTitle` answers 200. `applicationIntroduction`, `applicationNotification`, `applicationFooter`, `applicationRightFooter` and the `/api/loginConfig` names `applicationDescription`, `applicationLeftSideFooter` and `applicationRightSideFooter` all answer `404 E1005 "Setting does not exist: <name>"` on GET and POST. `applicationTitle` and `keyUseCustomLogoFront` are listed in `GET /api/systemSettings` again.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Only `applicationTitle` answers 200; `applicationIntroduction`, `applicationNotification`, `applicationFooter`, `applicationRightFooter` and the `/api/loginConfig` names `applicationDescription`, `applicationLeftSideFooter`, `applicationRightSideFooter` answer `404 E1005 "Setting does not exist: <name>"` on GET (and the first four on POST). `GET /api/systemSettings` lists `applicationTitle`, `keyStyle` and `keyUseCustomLogoFront` on 2.42.7. The listing one-liner in the repro uses a case-sensitive `^(key)?(Application|...)` regex, which can never print `applicationTitle`, so the earlier "listing no longer includes `applicationTitle`" readings on 2.42.6 and 2.43.1 may be that regex rather than the server.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Only `applicationTitle` answers 200; `applicationIntroduction`, `applicationNotification`, `applicationFooter`, `applicationRightFooter` and the `/api/loginConfig` names `applicationDescription`, `applicationLeftSideFooter` and `applicationRightSideFooter` answer `404 E1005 "Setting does not exist: <name>"` on POST (and GET where tried), and play answers the same on GET. `applicationTitle` and `keyUseCustomLogoFront` are listed in `GET /api/systemSettings`. `keyStyle`, which the repro lists among the system-setting keys, is no longer a system setting on 2.43.2: `GET /api/systemSettings/keyStyle` answers `404 E1005` locally and on play, and the key is readable only as `/api/userSettings/keyStyle`. That is one more login-page key whose home differs by release.

**Repro (against any v42 instance):**

```bash
# These key names look obvious from `/api/loginConfig` but most don't exist:
for name in applicationTitle applicationIntroduction applicationNotification applicationFooter applicationRightFooter; do
  curl -s -u admin:district -X POST -H 'Content-Type: text/plain' \
    --data "test-$name" "http://localhost:8080/api/systemSettings/$name" \
    -w "  $name -> %{http_code}\n"
done
#   applicationTitle       -> 200
#   applicationIntroduction -> 404  "Setting does not exist"
#   applicationNotification -> 404
#   applicationFooter       -> 404
#   applicationRightFooter  -> 404

# The real keys are mostly `key`-prefixed but `applicationTitle` is not:
curl -s -u admin:district http://localhost:8080/api/systemSettings \
  | python3 -c "import json,sys,re;d=json.load(sys.stdin);\
    [print(k) for k in sorted(d) if re.search('^(key)?(Application|Login|Custom)',k)]"
# applicationTitle
# keyApplicationFooter
# keyApplicationIntro
# keyApplicationNotification
# keyApplicationRightFooter
# keyCustomLoginPageLogo
# keyStyle
# keyUseCustomLogoFront
# ...
```

**Expected:** either all five application-text settings share a naming scheme (all prefixed or none), or `/api/loginConfig` uses the real wire-key names in its response so callers can round-trip read → mutate.

**Actual:** `/api/loginConfig` advertises field names `applicationTitle`, `applicationDescription`, `applicationNotification`, `applicationLeftSideFooter`, `applicationRightSideFooter` — none of which match the writeable system-setting keys (`applicationTitle`, `keyApplicationIntro`, `keyApplicationNotification`, `keyApplicationFooter`, `keyApplicationRightFooter`). A naive "read-modify-write" using the loginConfig response as-is fails with `Setting does not exist` on four of five fields.

**Impact:** any branding / deployment tool that tries to diff login-page state against a preset has to maintain its own translation table from loginConfig field → systemSettings key. Not documented anywhere in the API reference.

**Workaround in this repo:** `dhis2w_client.v{41,42,43}.customize.CustomizeAccessor` and `infra/login-customization/preset.json` hardcode the five correct wire-key names. See `docs/architecture/customize-plugin.md` for the field↔key mapping.

**Expected improvement:** either rename the system-setting keys so `/api/loginConfig` field names match (preferred — it's a greenfield rename in the DHIS2 codebase, no external API contract is broken because system-settings POST and loginConfig GET aren't the same endpoint), or document the translation table prominently next to `/api/loginConfig` and `/api/systemSettings`.

**How to know it's fixed:** `POST /api/systemSettings/applicationIntroduction` with body `"x"` returns 200 — or the DHIS2 docs gain a "login-page settings" page that enumerates every wire-key name that affects `/api/loginConfig`.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_10_live_verifier`

---

### 11. `POST /api/staticContent/logo_front` succeeds but DHIS2 keeps serving the built-in default until `keyUseCustomLogoFront=true` is also set

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`).

**Status per major (local stacks, 2026-09-07):** STILL on all three: with `keyUseCustomLogoFront=false` the upload answers 204 and `GET /api/staticContent/logo_front` keeps serving the built-in default until the flag is set.

**Status (2026-09-11):** STILL on all three: the upload answers `204` and the built-in 3082-byte logo keeps being served until `keyUseCustomLogoFront=true` is set.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. With `keyUseCustomLogoFront=false` the upload answers `204`, `GET /api/staticContent/logo_front.png` keeps redirecting to the built-in 3082-byte `/dhis-web-commons/security/logo_front.png`, and `loginConfig.useCustomLogoFront` stays `false`; the uploaded bytes are served only after the flag is set to `true`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. With `keyUseCustomLogoFront=false` the upload answers `204`, `GET /api/staticContent/logo_front.png` redirects to the built-in 3082-byte `/dhis-web-commons/security/logo_front.png`, and `loginConfig.useCustomLogoFront` is `false`; the uploaded bytes are served only after the flag is set to `true`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. With `keyUseCustomLogoFront=false` the upload answers `204`, `GET /api/staticContent/logo_front.png` keeps redirecting (`302`) to the built-in 3082-byte `/dhis-web-commons/security/logo_front.png`, and `loginConfig.useCustomLogoFront` stays `false`; the uploaded bytes are served only after the flag is set to `true`.

**Repro (against any v42 instance):**

```bash
# 1. Upload a custom logo — HTTP 204, bytes land on disk:
curl -s -u admin:district -F "file=@my_logo.png;type=image/png" \
  http://localhost:8080/api/staticContent/logo_front -w "upload %{http_code}\n"
# upload 204

# 2. Read it back — gets a 302 to the DHIS2 default, NOT the uploaded bytes:
curl -sL -u admin:district http://localhost:8080/api/staticContent/logo_front.png -o /tmp/got.png \
  -w "final %{url_effective} (%{size_download} bytes)\n"
# final http://localhost:8080/dhis-web-commons/security/logo_front.png (3082 bytes)
# ^ 3082 bytes = DHIS2 built-in, not my_logo.png

# 3. Flip the magic flag and re-fetch — now DHIS2 serves the uploaded bytes:
curl -s -u admin:district -X POST -H 'Content-Type: text/plain' --data 'true' \
  http://localhost:8080/api/systemSettings/keyUseCustomLogoFront
curl -sL -u admin:district http://localhost:8080/api/staticContent/logo_front.png -o /tmp/got2.png \
  -w "final %{url_effective} (%{size_download} bytes)\n"
# final http://localhost:8080/api/staticContent/logo_front.png (<my upload size> bytes)
```

**Expected:** `POST /api/staticContent/logo_front` either (a) stores the file AND activates it (one call, one effect), or (b) returns 4xx / a response body that tells the caller another step is needed. Same for `logo_banner`.

**Actual:** the POST silently stores the file under `DHIS2_HOME/files/document/logo_front` but leaves `keyUseCustomLogoFront` at its default `false`. Subsequent GETs serve the built-in default from the webapp classpath. The caller has no feedback that the upload had no user-visible effect until they look at `/api/loginConfig.useCustomLogoFront` or try a GET.

**Impact:** every first-time caller of the customisation API spends time figuring out why their upload didn't take. The same trap applies to the banner via `keyUseCustomLogoBanner`.

**Workaround in this repo:** `Dhis2Client.customize.upload_logo_front(...)` automatically POSTs `keyUseCustomLogoFront=true` after the staticContent upload (same for banner). Callers never need to know the flag exists. See `packages/dhis2w-client/src/dhis2w_client/v{41,42,43}/customize.py`.

**Expected improvement:** either auto-activate on successful upload, or return a 201 with a body like `{"httpStatus":"OK","activated":false,"nextStep":"POST /api/systemSettings/keyUseCustomLogoFront=true"}` so the caller knows. Documenting the two-step dance in the API reference would also help.

**How to know it's fixed:** after a single `POST /api/staticContent/logo_front` upload, `GET /api/staticContent/logo_front.png` serves the uploaded bytes (no 302 to `/dhis-web-commons/security/logo_front.png`) AND `/api/loginConfig.useCustomLogoFront` is `true`, without any additional `POST /api/systemSettings/keyUseCustomLogoFront` call.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_11_live_verifier`

---

### 12. DHIS2 login app leaves `html` transparent, so browser zoom > 100% exposes the browser's background below the page

**Observed on:** DHIS2 `2.42.4` (core image `dhis2/core:42`, login app `apps/dhis2-login-app` bundle `main-Dmx4sX17.css` / `app-DHjc329F.css`).

**Status (2026-09-07):** not retested; the symptom needs a visual check at browser zoom levels and no headless probe expresses it.

**Status (2026-09-11):** not retested, for the same reason as on 2026-09-07: the symptom needs a visual check at browser zoom levels and no headless probe expresses it.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, on CSS evidence. The login app ships the same `main-Dmx4sX17.css` bundle, and its inline styles still set `body { background: #2a5298 }` and `.app { height: 100vh }` without touching `html`, whose computed background is `rgba(0, 0, 0, 0)`. The zoomed view was not checked visually.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, on CSS evidence. The login app is served at `/login/` (`/dhis-web-login/` answers `301`), and its lazy chunk `app-5xT9c-9H.js` (stylesheet `app-DHjc329F.css`) carries `body { padding: 0; margin: 0; background: #2a5298; }` and `.app { ... height: 100vh; ... }`. The only `html` rule in the bundles is the `html{line-height:1.15;...}` reset, so `html` gets no background. The zoomed view was not checked visually.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, on CSS evidence. The login app is served at `/dhis-web-login/` (`/login/` answers `302` there, the reverse of 2.44) with the same `main-Dmx4sX17.css`; its lazy chunk `app-ePmsvDI-.js` (stylesheet `app-DHjc329F.css`) carries `body { padding: 0; margin: 0; background: #2a5298; }` and `.app { ... height: 100vh; ... }`. The only `html` rules are the `html{line-height:1.15;...}` reset and the UI library's CSS-variable block, so `html` gets no background. The zoomed view was not checked visually.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, on CSS evidence. The login app is served at `/login/` (`/dhis-web-login/` answers `301`) with `main-Dmx4sX17.css` and the lazy chunk `app-pARObghn.js` / `app-DHjc329F.css`; the chunk's inline styles set `body { padding: 0; margin: 0; background: #2a5298; }` and `.app { ... height: 100vh; width: 100vw; }`, and the only `html` rules are the normalize reset and a CSS-variable block. In headless Chromium the computed `html` background is `rgba(0, 0, 0, 0)`. The zoomed view was not checked visually. A caveat before reporting: under CSS background propagation, when `html` has no background the `body` background is painted on the whole canvas, so a transparent `html` alone should not expose a band below a blue `body`, and headless Chromium at 100% shows `body` filling the viewport. The CSS evidence matches the entry, but the mechanism it names may not be what produces the band; a visual check at 110 to 125% zoom settles it.

**Repro:**

1. Load `http://localhost:8080/dhis-web-login/` in Chrome on a HiDPI display.
2. Zoom to 110% or 125% (`Cmd +` on macOS, `Ctrl +` on Linux/Windows) — or alternatively use a tall window (e.g. 1305px viewport height) where CSS `100vh` resolves to fewer pixels than the actual window area due to toolbar/zoom.
3. Observe the login page: blue fills the top portion, a solid black band spans the bottom portion.

```js
// In DevTools:
getComputedStyle(document.documentElement).backgroundColor
// > "rgba(0, 0, 0, 0)"
getComputedStyle(document.body).backgroundColor
// > "rgb(42, 82, 152)"
getComputedStyle(document.querySelector('.app')).height
// > "900px"        // == CSS 100vh
document.body.offsetHeight
// > 900            // < window.innerHeight when zoomed
```

**Expected:** the `html` element also has `background: #2a5298` (or the `.app` container has `min-height: 100%` plus a background chain that reaches `html`), so the blue fills the actual viewport at any zoom level.

**Actual:** the login-app inline `<style>` tag sets:

```css
body { padding: 0; margin: 0; background: #2a5298; }
.app { display: flex; flex-direction: column; height: 100vh; width: 100vw; }
```

— but never touches `html`. When `.app` is shorter than the browser's visible height, the transparent html shows through as whatever the browser's default is (dark grey/black in dark-theme Chrome, white in light).

**Impact:** on any machine with non-100% zoom or a tall window, the login page looks broken. Particularly visible on 4K/HiDPI monitors where users commonly run at 110–150% zoom.

**Workaround in this repo:** none available through the DHIS2 API. `POST /api/files/style` only affects post-auth pages; the login app is a separate React bundle that doesn't include it. A full `loginPageTemplate` replacement is too heavy for a single CSS rule. Documented as a known limitation in `docs/architecture/customize-plugin.md`.

**Expected improvement:** add `html { background: #2a5298; min-height: 100vh; }` to the login-app's inline styles (or, better, to the bundled CSS). One line fix.

**How to know it's fixed:** load the login page at 125% browser zoom — blue fills the entire viewport with no black band at the bottom.

**Verifier:** `packages/dhis2w-client/tests/test_upstream_bugs.py::test_bug_12_live_verifier`

---

## Route API

**Summary.** The route API's `api-token` authentication sends `Authorization: ApiToken <value>` rather than the standard `Bearer` scheme, so an upstream service that expects a bearer token refuses the routed call. #57 is not a defect: it records that the public-route authority is `F_ROUTE_PUBLIC_ADD`, resource name first like every other metadata object, because a transposed spelling circulates in third-party tooling and never matches a granted authority.

**Versions affected:** 2.41.10 (1 of 3), 2.42.7 (3 of 3), 2.43.2 (3 of 3), 2.44-SNAPSHOT `c48aedc` (2 of 3). Not retested or inconclusive: 2 on 2.41.10, 1 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#4e](#4e-dhis2-route-api-api-token-auth-sends-authorization-apitoken-value--not-the-standard-bearer-scheme), [#57](#57-the-dhis2-public-route-authority-is-f_route_public_add-not-f_public_route_add), [#158](#158-a-route-forwards-the-callers-dhis2-username-x-forwarded-user-and-user-agent-to-the-third-party-target).

### 4e. DHIS2 Route API `api-token` auth sends `Authorization: ApiToken <value>` — not the standard `Bearer` scheme

**Observed on:** DHIS2 `2.42.4`.

A route configured with `"auth": {"type": "api-token", "token": "..."}` causes DHIS2 to call the upstream URL with `Authorization: ApiToken <token>` — a DHIS2-specific scheme, not the standard OAuth2 `Authorization: Bearer <token>`.

**Status per major (local stacks, 2026-09-07):** STILL on `2.41.9.1`, `2.42.6.0` and `2.43.1.0`: a route with `auth: {type: api-token, token: ...}` run against `https://httpbin.org/headers` echoes `Authorization: ApiToken <value>`.

**Status (2026-09-11):** STILL on all three: the route echoes `"Authorization": "ApiToken <value>"`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. A route with `auth: {type: api-token, token: observed-value}` run against `https://httpbin.org/headers` echoes `"Authorization": "ApiToken observed-value"`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. A route with `auth: {type: api-token, token: observed-value}` run against `https://httpbin.org/headers` echoes `"Authorization": "ApiToken observed-value"`, plus `X-Forwarded-User: admin` (#158).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. A route with `auth: {type: api-token, token: observed-value}` run against `https://httpbin.org/headers` echoes `"Authorization": "ApiToken observed-value"`, plus `X-Forwarded-User: admin` and the caller's `User-Agent` (#158).

**Repro:**

```bash
# 1. Create a route pointing at httpbin's header-echo endpoint.
curl -s -u admin:district -X POST http://localhost:8080/api/routes \
  -H 'Content-Type: application/json' \
  -d '{"code":"T","name":"t","url":"https://httpbin.org/headers",
       "auth":{"type":"api-token","token":"observed-value"}}'
# -> "uid": "<route-uid>"

# 2. Run it. httpbin echoes the request headers.
curl -s -u admin:district http://localhost:8080/api/routes/<route-uid>/run
# -> {"headers": {"Authorization": "ApiToken observed-value", ...}}
```

The header value is `ApiToken observed-value`, not `Bearer observed-value`.

**Expected:** The OAuth2 `Bearer` scheme (RFC 6750) is the universal format for API tokens over HTTP. `api-token` should send `Authorization: Bearer <token>` so upstream APIs built against the standard work without per-server customisation. If a DHIS2-specific scheme is genuinely required, the config type name should reflect that (e.g. `"type": "dhis2-api-token"`) rather than the generic `api-token`.

**Actual:** `ApiToken <value>`. Breaks integration with any upstream that expects the standard Bearer scheme (most OAuth2 resource servers, GitHub PATs, Slack bot tokens, httpbin.org/bearer, etc.).

**Impact:**
- Common public APIs reject the upstream call with 401 "invalid_token" or "missing Bearer scheme".
- Integrators can't use off-the-shelf Bearer-auth endpoints without wrapping them in a shim that rewrites the Authorization header.
- Cascading into our tooling: `d2w route run` then surfaces the 401 as "auth error at GET /api/routes/.../run", suggesting a DHIS2-side auth problem when the failure is actually on the upstream leg.

**Workaround in this repo:** None. Our `examples/cli/route_register_and_run.sh` targets httpbin.org/headers (which echoes whatever DHIS2 sends) instead of httpbin.org/bearer (which rejects the non-standard scheme).

**How to know it's fixed:** The curl repro above shows `"Authorization": "Bearer observed-value"`.

---

### 57. The DHIS2 public-route authority is `F_ROUTE_PUBLIC_ADD`, not `F_PUBLIC_ROUTE_ADD`

Not a DHIS2 defect; a naming trap that the security-auditor-app fell into and
that the security taxonomy in this repo must avoid. The DHIS2 Route metadata
object derives its create authority from its schema descriptor as
`F_ROUTE_PUBLIC_ADD` (resource name first, then the `*_PUBLIC_ADD` suffix, like
every other `MetadataObject`). The auditor app's `PRIVILEGED_AUTHORITIES`
constant lists `F_PUBLIC_ROUTE_ADD`, a transposed name that exists nowhere in
the DHIS2 source and therefore can never match a granted authority.

**Observed on:** DHIS2 v41-v43. Verified in the local source checkout
(`/Users/netromsb/develop/dhis2/GARAGE/SLOT3/dhis-2`) on `origin/2.41`,
`origin/2.42`, and the `2.44-SNAPSHOT` dev line (2026-06-25).

**Status (2026-09-11):** not retested; a source-reading entry, as on 2026-09-07.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL, now confirmed live rather than from source. `/api/schemas/route` declares `CREATE_PUBLIC` as `F_ROUTE_PUBLIC_ADD` (plus `F_ROUTE_PRIVATE_ADD` and `F_ROUTE_DELETE`), and `/api/authorities` (200) lists `F_ROUTE_PUBLIC_ADD` and `F_IMPERSONATE_USER` with no `F_PUBLIC_ROUTE_ADD`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL, confirmed live. `/api/schemas/route` declares `CREATE_PUBLIC` as `F_ROUTE_PUBLIC_ADD` (plus `F_ROUTE_PRIVATE_ADD`, `F_ROUTE_DELETE`), and `/api/authorities` (200) lists `F_ROUTE_PUBLIC_ADD` and `F_IMPERSONATE_USER` with no `F_PUBLIC_ROUTE_ADD`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, confirmed live on v43 for the first time. `/api/schemas/route` declares `CREATE_PUBLIC` as `F_ROUTE_PUBLIC_ADD` (plus `F_ROUTE_PRIVATE_ADD`, `F_ROUTE_DELETE`), and `/api/authorities` (200) lists `F_ROUTE_PUBLIC_ADD` and `F_IMPERSONATE_USER` with no `F_PUBLIC_ROUTE_ADD`, locally and on play `stable-2-43-2`.

**Repro (against the DHIS2 source):**

```bash
cd /Users/netromsb/develop/dhis2/GARAGE/SLOT3/dhis-2
# Real authority, declared in the Route schema descriptor:
git show origin/2.41:dhis-2/dhis-services/dhis-service-schema/src/main/java/org/hisp/dhis/schema/descriptors/RouteSchemaDescriptor.java \
  | grep F_ROUTE_PUBLIC_ADD
#   schema.add(new Authority(AuthorityType.CREATE_PUBLIC, List.of("F_ROUTE_PUBLIC_ADD")));
# The app's name, matches nothing:
git grep -l F_PUBLIC_ROUTE_ADD origin/2.41 origin/2.42 -- '*.java'
# (no output)
```

`F_IMPERSONATE_USER` (the other privilege-escalation authority in the same app
list) IS correct and has existed since 2.41.0 (`Authorities.java`, commit
#14980, 2023-08-30), so the taxonomy maps it as-is.

**Expected:** the auditor app would key on `F_ROUTE_PUBLIC_ADD` and flag route
managers.

**Actual:** the app keys on `F_PUBLIC_ROUTE_ADD`; on any real DHIS2 instance the
holder query returns nobody, so the app's route-manager check is a silent
no-op.

**Workaround in this repo:** the dangerous-authority taxonomy uses the correct
name. The `route_management` category in
[`dhis2w_security/core/authorities.py`](https://github.com/winterop-com/dhis2w-security/blob/main/src/dhis2w_security/core/authorities.py) lists
`F_ROUTE_PUBLIC_ADD` (plus `F_ROUTE_PRIVATE_ADD` / `F_ROUTE_DELETE`), so a role
granting it is flagged HIGH by the `roles` check. We key the taxonomy on the
authority NAME, not the live `/api/authorities` endpoint (which 500s on v41,
#45 above), so the mapping works on every version regardless.

**How to know it's relevant upstream:** raise it against the auditor app, not
DHIS2; the constant is the app's bug.
**Status (2026-09-07):** unchanged; a source-reading entry, not re-run.

---

### 158. A route forwards the caller's DHIS2 username (`X-Forwarded-User`) and `User-Agent` to the third-party target

`GET /api/routes/{uid}/run` adds `X-Forwarded-User: <username>` to the request it sends to the
route's target URL and passes the caller's own `User-Agent` through. Neither the route definition
nor the Route API documentation mentions either header, and the route has no setting to turn them
off. The target, often a third-party service, learns which DHIS2 account ran the route.

**Observed on:** `2.42.7` rev `633b694` and `2.43.2` rev `13927ae` (local stacks), 2026-10-27, on a
route to `https://httpbin.org/headers`, which echoes the headers it receives.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW: the echo carries `"X-Forwarded-User": "admin"`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NEW: the echo carries `"X-Forwarded-User":"admin"` and `"User-Agent":"curl/8.7.1"`, the caller's client.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district
curl -s -u $A -X POST -H 'Content-Type: application/json' $U/api/routes \
  -d '{"id":"W43BRoute01","code":"W43B_ROUTE_APITOKEN","name":"W43B route api-token","url":"https://httpbin.org/headers","auth":{"type":"api-token","token":"observed-value"}}'
# 201
curl -s -u $A $U/api/routes/W43BRoute01/run
# {"headers":{"Accept":"*/*","Accept-Encoding":"gzip","Authorization":"ApiToken observed-value","Host":"httpbin.org",
#  "User-Agent":"curl/8.7.1","X-Forwarded-User":"admin", ...}}   200
curl -s -u $A -X DELETE $U/api/routes/W43BRoute01      # 200
```

**Expected:** the request to the target carries what the route definition says (its URL, its
`auth`, any headers it lists), and identifying the DHIS2 user to the target is a per-route choice
the documentation describes.

**Actual:** every route run tells the target the DHIS2 username and the caller's `User-Agent`.

**Impact:** a route to an external service discloses the identity of every DHIS2 user who runs it,
which a data-protection review of the integration has to know about and cannot turn off. Possibly
deliberate, for audit on the target's side; if so, it belongs in the Route API documentation and in a
route setting.

**Workaround in this repo:** none.

**How to know it's fixed:** the echo above carries no `X-Forwarded-User` unless the route asks for
it, or the documentation describes the header.

---

## Web API response envelope and list paging

**Summary.** The response envelope names a created object's identifier `uid` while every read names it `id`, on 2.44 list reads with a plain `fields=` selection are answered by the Gist engine, adding a `gist` key, reordering the pager and downgrading `nextPage` to `http://` behind TLS, and an anonymous API read is answered with a redirect to the login page rather than a `401` unless it sends `X-Requested-With`. A client parsing one envelope shape across create, read, list and refusal needs a special case for each.

**Versions affected:** 2.41.10 (1 of 3), 2.42.7 (2 of 3), 2.43.2 (2 of 3), 2.44-SNAPSHOT `c48aedc` (2 of 3). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#4f](#4f-dhis2s-webmessageresponse-envelope-names-the-created-objects-identifier-uid-not-id), [#136](#136-list-reads-with-a-plain-fields-selection-are-answered-by-the-gist-engine-an-extra-gist-true-key-a-reordered-pager-and-a-nextpage-downgraded-to-http-behind-tls), [#147](#147-an-anonymous-web-api-read-without-x-requested-with-is-redirected-to-the-login-page-on-243-over-http-behind-tls).

### 4f. DHIS2's WebMessageResponse envelope names the created object's identifier `uid`, not `id`

**Observed on:** DHIS2 `2.42.4`. Consistent across `/api/routes`, `/api/oAuth2Clients`, `/api/apiToken`, `/api/organisationUnits`, `/api/dataElements` — anything that returns an `ObjectReportWebMessageResponse`.

**Status per major (local stacks, 2026-09-07):** STILL on all three: every create envelope names the identifier `uid` and every read names it `id`. The `responseType` value is `ObjectReport` on all three releases, not the `ObjectReportWebMessageResponse` the sample bodies above show.

**Status (2026-09-11):** STILL on all three: every create envelope names the identifier `uid` and every read names it `id`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. Create envelopes (`/api/routes`, `/api/users`) name the identifier `response.uid` with `responseType: "ObjectReport"`, and reads name it `id`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. Create envelopes (`/api/dataElements`, `/api/routes`) and the route delete name the identifier `response.uid` with `responseType: "ObjectReport"`, and reads name it `id`.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL. Create envelopes (`/api/dataElements`, `/api/routes`, `/api/visualizations`, `/api/documents`, `/api/maps`) and the route delete name the identifier `response.uid` with `responseType: "ObjectReport"`, and reads name it `id`.

**Repro:**

```bash
# POST creates an object. Response wraps it in a WebMessageResponse:
curl -s -u admin:district -X POST http://localhost:8080/api/routes \
  -H 'Content-Type: application/json' \
  -d '{"code":"T","name":"t","url":"https://httpbin.org/get"}'
# {
#   "httpStatus": "Created", "httpStatusCode": 201, "status": "OK",
#   "response": {
#     "uid": "ujvQ0frIFA6",               <-- uid
#     "klass": "org.hisp.dhis.route.Route",
#     "errorReports": [],
#     "responseType": "ObjectReportWebMessageResponse"
#   }
# }

# GET returns the object directly. The identifier is `id`:
curl -s -u admin:district http://localhost:8080/api/routes/ujvQ0frIFA6
# { "id": "ujvQ0frIFA6", "code": "T", "name": "t", ... }
```

**Expected:** Consistent field name for the object identifier. Either always `id` (matches the object's own model, `/api/schemas/<resource>.id`) or always `uid` — but not both depending on which endpoint you hit. Almost every client ends up with parsing branches like `response.get("response", {}).get("uid") or response.get("id")` to handle both.

**Actual:** POST/PUT/DELETE wrap the identifier as `response.response.uid`. GET returns `id` at the top level. JSON Patch (`PATCH`) returns the full object (so `id`). This is reflected in DHIS2's Java classes: `ObjectReport` has a `uid` field, `BaseIdentifiableObject` has an `id` field, and they're serialised as named.

**Impact:**
- Callers that capture the UID after a POST must reach into `response.response.uid`, not `response.id`.
- Copy/paste between "I created this" and "fetch by UID" paths requires renaming the field.
- Generated pydantic models from `/api/schemas` use `id` (correctly — matches the object shape), but the WebMessageResponse envelope isn't schema-driven so callers have no typed model to work with for writes.

**Workaround in this repo:** Several shell + Python callers use `response.get("response", {}).get("uid") or response.get("id") or ""` as a defensive two-field lookup. See `packages/dhis2w-core/src/dhis2w_core/v{41,42,43}/plugins/dev/sample.py:sample_route_command` for one example. A single WebMessageResponse pydantic model in `dhis2w-client` would let us type this once (follow-up).

**How to know it's fixed:** The POST response above shows `"response": {"id": "..."}` — matching the GET shape.

---

### 136. List reads with a plain `fields=` selection are answered by the Gist engine: an extra `"gist": true` key, a reordered pager, and a `nextPage` downgraded to `http://` behind TLS

**Observed on:** `2.44-SNAPSHOT` rev `b732899`, local stack and play `dev`, 2026-10-01. Not on
`2.43.1` or `2.42.6` (play `stable-2-43-1`, `stable-2-42-6`), which answer the classic shape with
an `https://` `nextPage` for the same requests.

**Status (2026-10-01):** new. 2.44-only for the Gist routing and the `http://` pager link. The
document's `servers[0].url` is `http://play.im.dhis2.org/<channel>/` on `2.42.6`, `2.43.1` and
2.44 alike, so that part is not new (see the OpenAPI document section).

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, locally and on play `dev` rev `1de7caa`. `fields=id`, `fields=id,name`, `fields=id,categoryCombo[id]` and `fields=id&filter=name:like:BCG` answer `"gist": true` with pager keys `page,pageSize,total,pageCount,nextPage` and an `http://` `nextPage` behind TLS; `fields=*`, `fields=:owner`, `query=` and a selection naming a field the schema lacks (`fields=id,noSuchField`) keep the classic shape with an `https://` `nextPage`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as on 2.42.6. Locally and on play `stable-2-42-7`, `fields=id`, `fields=id,name`, `fields=id,categoryCombo[id]`, `fields=id&filter=name:like:BCG`, `fields=*` and `fields=:owner` all answer the classic shape: no `gist` key, pager keys `page,total,pageSize,nextPage,pageCount`, and an `https://` `nextPage` on play.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE, as on 2.43.1. On play `stable-2-43-2` and locally, the same six selections answer the classic shape: no `gist` key, pager keys `page,total,pageSize,nextPage,pageCount`, and an `https://` `nextPage` on play. The Gist routing stays 2.44-only.

**Repro:**

```bash
curl -s -u admin:district 'https://play.im.dhis2.org/dev/api/dataElements?fields=id&pageSize=1' \
  | jq -c '{gist, next: .pager.nextPage}'
# {"gist":true,"next":"http://play.im.dhis2.org/dev/api/dataElements?fields=id&pageSize=1&page=2"}

curl -s -u admin:district 'https://play.im.dhis2.org/dev/api/dataElements?fields=*&pageSize=1' \
  | jq -c '{gist, next: .pager.nextPage}'
# {"gist":null,"next":"https://play.im.dhis2.org/dev/api/dataElements?page=2&pageSize=1&fields=*"}

curl -s -u admin:district 'https://play.im.dhis2.org/stable-2-43-1/api/dataElements?fields=id&pageSize=1' \
  | jq -c '{gist, next: .pager.nextPage}'
# {"gist":null,"next":"https://play.im.dhis2.org/stable-2-43-1/api/dataElements?page=2&pageSize=1&fields=id"}
```

**Expected:** `/api/<type>` answers one response shape whichever engine serves it, and `nextPage`
uses the scheme the client used (`X-Forwarded-Proto`).

**Actual:** `fields=id`, `fields=id,name` and `fields=id,categoryCombo[id]` answer with an
undeclared top-level `"gist": true`, a pager whose keys come in another order
(`page, pageSize, total, pageCount` against `page, total, pageSize, pageCount`) and a `nextPage` on
`http://`; `fields=*`, `fields=:owner` and requests with `query=` keep the classic shape and
`https://`. The filters checked (`name:like`, `name:ilike`, two filters with `rootJunction=OR`,
`level:eq:2` with `order=name:desc`) give the same totals and first row under both engines, so only
the envelope differs. Locally both engines write `http://`, so the scheme half only shows behind a
TLS proxy.

**Impact:** a list model that forbids extra keys refuses the response depending on the `fields=`
value, and a client that follows `nextPage` behind TLS is downgraded to plain HTTP or redirected.

**Workaround in this repo:** none yet.

**How to know it's fixed:** the three reads above answer the same keys, and both `nextPage` links
start with `https://`.

---

### 147. An anonymous Web API read without `X-Requested-With` is redirected to the login page, on 2.43 over `http://` behind TLS

**Observed on:** play `stable-2-43-2` and `stable-2-42-7`, 2026-10-27.

**Status (2026-10-27):** new. On `2.43.2` the redirect also leaves TLS; on `2.42.7` it stays on `https://`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. On play `stable-2-42-7`, anonymous `/api/system/info` and `/api/me` with `Accept: application/json` answer `302` to `https://play.im.dhis2.org/stable-2-42-7/dhis-web-login/` (TLS kept), and `401` JSON with `X-Requested-With: XMLHttpRequest`. The local 2.42.7 stack answers the same pair (`302 http://localhost:8080/dhis-web-login/`, `401` JSON).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, and now also on the local stack. On play `stable-2-43-2`, anonymous `/api/system/info` and `/api/me` with `Accept: application/json` answer `302` to `http://play.im.dhis2.org/stable-2-43-2/login/` (TLS dropped), and `401` JSON with `X-Requested-With: XMLHttpRequest`. The local 2.43.2 stack answers the same pair (`302 http://localhost:8080/login/`, `401` JSON). The local stacks of both releases ignore `X-Forwarded-Proto: https` on the redirect, which may be the local Tomcat proxy configuration rather than DHIS2.

**Repro:**

```bash
B=https://play.im.dhis2.org/stable-2-43-2
curl -s -o /dev/null -w '%{http_code} %{redirect_url}\n' -H 'Accept: application/json' $B/api/system/info
# 302 http://play.im.dhis2.org/stable-2-43-2/login/
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' -H 'X-Requested-With: XMLHttpRequest' $B/api/system/info
# 401 application/json;charset=UTF-8
curl -s -o /dev/null -w '%{http_code} %{redirect_url}\n' -H 'Accept: application/json' \
  https://play.im.dhis2.org/stable-2-42-7/api/system/info
# 302 https://play.im.dhis2.org/stable-2-42-7/dhis-web-login/
```

**Expected:** an unauthenticated request under `/api` answers `401` with the JSON error envelope,
whatever its headers, the way it does once `X-Requested-With: XMLHttpRequest` is sent. A redirect
issued behind TLS keeps the `https://` scheme.

**Actual:** without `X-Requested-With`, `/api/system/info` and `/api/me` answer `302` to the login
page, even with `Accept: application/json`. On `2.43.2` the `Location` is `http://`, so a client
following it leaves TLS; on `2.42.7` it is `https://`.

**Impact:** a client that tells a DHIS2 instance from another host by reading `/api/system/info`
anonymously gets a login page instead of the JSON envelope, and concludes the host is not DHIS2. A
client following the redirect behind TLS is sent to plain HTTP on 2.43.

**Workaround in this repo:** the canonical-URL probe sends `X-Requested-With: XMLHttpRequest`
(`_probe_looks_like_dhis2` in `packages/dhis2w-client/src/dhis2w_client/v{41,42,43,44}/client.py`),
and `Dhis2Client(..., follow_redirects_with_auth=True)` adopts a redirect target without the probe.

**How to know it's fixed:** the first read above answers `401` with a JSON body, and a redirect
behind TLS names `https://`.

---

## Maintenance API

**Summary.** `POST /api/maintenance` answers success to any query flag name, real or invented, while the path form refuses an unknown name. A misspelled maintenance flag looks like a successful run.

**Versions affected:** 2.41.10 (1 of 1), 2.42.7 (1 of 1), 2.43.2 (1 of 1), 2.44-SNAPSHOT `c48aedc` (1 of 1). Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#126](#126-post-apimaintenance-answers-success-to-any-query-flag-name-real-or-invented-while-the-path-form-refuses-an-unknown-name).

### 126. `POST /api/maintenance` answers success to any query flag name, real or invented, while the path form refuses an unknown name

The maintenance endpoint's query form accepts every parameter name it is given.
A real flag, a flag that exists on another major, and a name invented for the
probe all answer `204` (or `200`), and nothing in the response says which of
them ran. The path form of the same endpoint does refuse an unknown name with a
`404`, so the server knows the difference and the query form does not report it.

**Observed on:** `dhis2/core:2.41.10.0` (rev `1a3484f`), `dhis2/core:2.42.6.0` (rev `dd8bdbb`) and
`dhis2/core:2.43.1.0` (rev `9cbfbf3`), local stacks.

**Status (2026-09-11):** new, from all three config batches. Present on `2.41.10`, `2.42.6` and `2.43.1`; the path-form contrast (`404` for an unknown path against `204` for an unknown flag) was probed on `2.41.10` and `2.42.6`.

**Status on 2.44 (v44 preview, rev b732899, 2026-10-01):** STILL. `POST /api/maintenance?W44FbogusFlag=true` and `?trackedEntityRemoval=true` answer 200 (204 on earlier majors), while `POST /api/maintenance/W44FbogusPath` answers 404 (a Tomcat HTML page); the document lists 17 flags.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL, unchanged from rev `b732899`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** STILL. `POST /api/maintenance?W42KbogusFlag=true` and `?trackedEntityRemoval=true` answer `204`, while `POST /api/maintenance/W42KbogusPath` answers `404` (a Tomcat HTML page); `/api/maintenance/` declares 17 flags, neither of the two accepted names among them. The soft-deleted-removal contrast was not run, since it would purge other batches' soft-deleted rows.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, now answering `200` with `{"httpStatus":"OK","httpStatusCode":200,"status":"OK"}` where 2.43.1 answered `204`, as 2.44 does. `POST /api/maintenance?W43KbogusFlag=true` and `?trackedEntityRemoval=true` both answer that 200, while `POST /api/maintenance/W43KbogusPath` answers `404` (a Tomcat HTML page); `/api/maintenance/` declares 17 flags, neither accepted name among them. The soft-deleted-removal contrast was not run.

**Repro** (each call made against a fixture whose tracked entity type is blocked by one
soft-deleted entity, re-attempting the type delete after each, so a success cannot be borrowed
from a previous call):

```bash
U=http://localhost:8080; A=admin:district

curl -s -o /dev/null -w '%{http_code}\n' -u $A -X POST "$U/api/maintenance?trackedEntityRemoval=true"
# -> 204   and the type still refuses:   409 E4030 "... associated with another object: TrackedEntity"
curl -s -o /dev/null -w '%{http_code}\n' -u $A -X POST "$U/api/maintenance?W4dGbogusFlag=true"
# -> 204   and the type still refuses
curl -s -o /dev/null -w '%{http_code}\n' -u $A -X POST "$U/api/maintenance?softDeletedTrackedEntityRemoval=true"
# -> 204   and the type then deletes:    200

# The path form does refuse an unknown name:
curl -s -o /dev/null -w '%{http_code}\n' -u $A -X POST "$U/api/maintenance/W4eGbogusPath"
# -> 404

# And the document does not list every name the query form accepts:
curl -su $A "$U/api/openapi/openapi.json" \
  | jq -c '[.paths."/api/maintenance/".post.parameters[].name]'
# 2.42.6 -> softDeletedDataValueRemoval, softDeletedEnrollmentRemoval, softDeletedEventRemoval,
#           softDeletedRelationshipRemoval, softDeletedTrackedEntityRemoval, zeroDataValueRemoval, ...
#           — neither `trackedEntityRemoval` nor `softDeletedTrackedEntityInstanceRemoval`, yet both 204
```

**Expected:** an unknown maintenance flag is refused, the way the path form refuses an unknown
path; or the response says which tasks ran.

**Actual:** `204` for every name. The caller cannot distinguish a flag that ran, a flag that
exists and did nothing, and a name that means nothing at all.

**Impact:** this is the cheapest way in the API to believe maintenance happened when it did not.
It is exactly how the `trackedEntityRemoval` spelling in #105 survived so long: it answers `204`
on every major and runs nothing on any of them. Per-major spelling differences compound it —
`2.41.10` runs both `softDeletedTrackedEntityRemoval` and
`softDeletedTrackedEntityInstanceRemoval`, `2.42.6` and `2.43.1` only the short one, and the wrong
spelling is a silent `204` rather than a refusal.

**Workaround in this repo:** nothing calls `/api/maintenance` in shipped code. A caller verifies
the effect — re-attempt the delete the maintenance was meant to unblock — rather than the status
code.

**How to know it's fixed:** `POST /api/maintenance?somethingInvented=true` answers `400` or `404`,
and the declared flag list matches what the endpoint accepts.

---

## Scheduler job notifications

**Summary.** On 2.43.2 and 2.44 a failed analytics job's notification feed is cleared about a second after its terminal row, so a client polling for the failure reason usually reads an empty feed; on 2.42.7 a failed data value import posts its terminal row at level `INFO`, so a client keying on the level reads success. Either way the notification feed does not reliably say that a job failed.

**Versions affected:** 2.42.7 (1 of 2), 2.43.2 (1 of 2), 2.44-SNAPSHOT `c48aedc` (1 of 2). Not seen on 2.41.10. Not retested or inconclusive: 1 on 2.41.10, 1 on 2.44-SNAPSHOT `c48aedc`. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#143](#143-2432-and-244-clear-a-failed-jobs-notification-feed-about-a-second-after-its-terminal-row), [#160](#160-2427-posts-a-failed-data-value-imports-terminal-notification-at-level-info).

### 143. 2.43.2 and 2.44 clear a failed job's notification feed about a second after its terminal row

On 2.43.2 and 2.44 a job that fails (here the analytics job, aborting on #36) posts its
terminal `completed: true` row and then empties its whole notification feed
within about a second. A client that polls `/api/system/tasks/{type}/{uid}`
every two seconds misses the terminal row about half the time and then sees an
empty list until it gives up. A job that succeeds keeps its feed.

**Observed on:** `2.44-SNAPSHOT` rev `b732899` (`dhis2/core-dev@sha256:19303b4f...`), local
stack with the Sierra Leone seed, and the v44 leg of the nightly e2e workflow (run
36818777342, `test_analytics_refresh_watch_completes` timed out after 600 s), and `2.43.2` rev
`13927ae` (local stack), 2026-10-27, where the feed of the failing analytics job (#36) empties
about half a second after its terminal row; the same e2e test has passed on the v43 leg. Not on `2.42.7`, whose analytics job does not fail.

**Status (2026-10-01):** new, from the first e2e run with a v44 leg.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL. A job configuration of type `ANALYTICS_TABLE` polled every 0.5 s holds 73 rows at t+18.6 s, only the terminal row (`completed: true`, ERROR) at t+19.2 s, and `[]` from t+19.8 s; an ad hoc `POST /api/resourceTables/analytics` run behaves the same, and a data integrity job keeps its completed rows for 30 s. `GET /api/scheduling/completed/ANALYTICS_TABLE` still returns the full stage tree, with the failing item and its SQL error, after the feed is empty.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE on v42. The analytics job does not fail here (#36), so a failing job was made from an async `POST /api/dataValueSets?async=true` with a truncated JSON body: the job ends `lastExecutedStatus: FAILED`, and `/api/system/tasks/DATAVALUE_IMPORT/{id}` polled every 0.6 s kept all six rows, the terminal `completed: true` row included, from t+1.3 s to t+24.4 s. That terminal row is posted at level `INFO` (#160).

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** STILL, the first confirmation on v43, so the defect is not 2.44-only; the title and Observed on now name 2.43.2. An ad hoc `POST /api/resourceTables/analytics` (job `HVCVzxDJRBq`, aborting on #36 at `analytics_event_iphinat79uw_2025_temp`) polled every 0.5 s held 70 rows at t+18.0 s, only the terminal row (`completed: true`, `ERROR "processing aborted: skipped stage, failing item caused abort. 0 successful and 1 failed items"`) at t+18.5 s, and `[]` from t+19.1 s; `lastExecutedStatus` is `FAILED` and `/api/scheduling/completed/ANALYTICS_TABLE` keeps the stage tree with the SQL error. It is not every failed job: a `DATAVALUE_IMPORT` job failed by a truncated body (`lastExecutedStatus: FAILED`) kept its six rows, terminal ERROR row included, for 30 s, as did a succeeding `DATA_INTEGRITY` job.

**Repro:**

```bash
B=http://localhost:8080
id=$(curl -su admin:district -X POST "$B/api/resourceTables/analytics?lastYears=1" | jq -r .response.id)
for i in $(seq 1 15); do
  curl -su admin:district "$B/api/system/tasks/ANALYTICS_TABLE/$id" | jq -c '[length, any(.[]; .completed)]'
  sleep 1
done
# t+6s [5,false]   t+9s [77,false]   t+10s [1,true]   t+11s [0,false] ... stays empty
curl -su admin:district "$B/api/jobConfigurations/$id?fields=jobStatus,lastExecutedStatus"
# {"jobStatus":"DISABLED","lastExecutedStatus":"FAILED"}
# A succeeding job (POST /api/dataIntegrity?checks=orgunits_invalid_geometry) keeps its
# completed row for as long as it was polled (30 s).
```

**Expected:** the terminal notification stays readable after the job ends, failed or not, as it
does for a job that succeeds.

**Actual:** the feed of a failed job is wiped within about a second of its terminal row.

**Impact:** any watcher that polls the task feed can miss the failure and wait until its own
timeout, reporting a hang instead of the error.

**Workaround in this repo:** `TaskModule.poll_once` in
`packages/dhis2w-client/src/dhis2w_client/v{41,42,43,44}/tasks.py` reads
`/api/jobConfigurations/{uid}` when a feed that had rows comes back empty, and ends the watch
from `lastExecutedStatus` (`FAILED` becomes an `ERROR` terminal notification).

**How to know it's fixed:** the repro's poll keeps returning the `completed: true` row after a
failed job ends.

---

### 160. 2.42.7 posts a failed data value import's terminal notification at level `INFO`

An async `/api/dataValueSets` import whose body cannot be read ends with
`lastExecutedStatus: FAILED`, but its terminal notification row (`completed: true`) carries level
`INFO` and the message "Import complete with status ERROR, 0 created, 0 updated, 0 deleted, 0
ignored". 2.43.2 posts the same failure's terminal row at `ERROR` ("Process failed: Non-null
post-condition failed after: Data value set import => Deserializing JSON").

**Observed on:** `2.42.7` rev `633b694` (local stack), 2026-10-27; `2.43.2` rev `13927ae` (local
stack), 2026-10-27, is the contrast.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NEW, found by the v42 batch while it made a failed job for #143.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE: the terminal row of the same failure is `ERROR`.

**Repro:**

```bash
U=http://localhost:8080; A=admin:district
id=$(curl -s -u $A -H Content-Type:application/json -X POST --data-binary '{"dataValues":[{"dataElement":' \
  "$U/api/dataValueSets?async=true" | jq -r .response.id)
sleep 3
curl -s -u $A "$U/api/system/tasks/DATAVALUE_IMPORT/$id" | jq -c '.[0]|{level,completed,message}'
# 2.42.7 -> {"level":"INFO","completed":true,"message":"Import complete with status ERROR, 0 created, 0 updated, 0 deleted, 0 ignored"}
curl -s -u $A "$U/api/jobConfigurations/$id?fields=lastExecutedStatus"
# {"lastExecutedStatus":"FAILED"}
```

**Expected:** a job that ends `FAILED` posts its terminal row at `ERROR`, as 2.43.2 does.

**Actual:** the terminal row says `INFO` while the job record says `FAILED`.

**Impact:** a watcher that keys on the terminal row's level, the natural reading of a notification
feed, reports a failed import as a success.

**Workaround in this repo:** none in code; the task watch reads `lastExecutedStatus` from
`/api/jobConfigurations/{uid}` only when a feed comes back empty (#143).

**How to know it's fixed:** the first `jq` prints `"level":"ERROR"` on a 2.42 release.

---

## Container image (2.44)

**Summary.** The 2.44 image has no shell and never reads `JAVA_OPTS`, so the established way to size the JVM does nothing, and `TrackedEntityAttribute.confidential` is gone from the schema. Deployments upgrading from 2.43 lose their memory settings without an error.

**Versions affected:** 2.44-SNAPSHOT `c48aedc` (1 of 1). Not seen on 2.41.10 or 2.42.7 or 2.43.2. Each issue's status lines give the release-by-release detail.

**Reported:** not yet.

**Issues:** [#135](#135-the-244-image-has-no-shell-and-never-reads-java_opts-and-trackedentityattributeconfidential-is-gone-from-the-schema).

### 135. The 2.44 image has no shell and never reads `JAVA_OPTS`, and `TrackedEntityAttribute.confidential` is gone from the schema

**Observed on:** `dhis2/core-dev@sha256:19303b4f1f27f9c5aea61f2cee6ec3c33cb7da157adc71048b14610f2e0e0a4f`
(`2.44-SNAPSHOT` rev `b732899`), 2026-10-01; the `confidential` half also on play `dev`. The
`dhis2/core` images for 2.41, 2.42 and 2.43 have a shell and read `JAVA_OPTS`.

**Status (2026-10-01):** new. 2.44-only on both parts: 2.43.1 and 2.42.6 list `confidential`
(`BOOLEAN`, not required) and serve it on `fields=id,confidential`.

**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06):** STILL on what can be observed. `docker image inspect dhis2/core-dev@sha256:4807b025...` shows Entrypoint `["java","-cp","@/app/jib-classpath-file","org.hisp.dhis.web.tomcat.Main"]`, User `65534`, no Healthcheck, and `CATALINA_OPTS` but no `JAVA_OPTS` in Env; the `docker run --entrypoint /bin/sh` check was not repeated. `/api/schemas/trackedEntityAttribute` lists no `confidential` property, locally and on play `dev` rev `1de7caa`.

**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27):** NOT APPLICABLE, as the entry says for the earlier majors. `dhis2/core:2.42.7.0` has Cmd `["catalina.sh","run"]` (user 65534, no image healthcheck), `docker exec dhis2 /bin/sh` works, and the running java process carries the `JAVA_OPTS` flags (`-Xms2g -Xmx4g -XX:+UseG1GC -javaagent:...glowroot.jar`). `/api/schemas/trackedEntityAttribute` lists `confidential` (`BOOLEAN`, not required) and `fields=id,confidential` serves it.

**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27):** NOT APPLICABLE. `dhis2/core:2.43.2.0` keeps the 2.41 to 2.43 contract: Cmd `["catalina.sh","run"]` (PID 1 is `docker-init -- catalina.sh run`), `docker exec dhis2 /bin/sh` works, and the JVM runs with `-Xmx4g` from `JAVA_OPTS`. `/api/schemas/trackedEntityAttribute` lists `confidential` (`BOOLEAN`, not required) and `fields=id,confidential` serves it, locally and on play.

**Repro:**

```bash
IMG=dhis2/core-dev@sha256:19303b4f1f27f9c5aea61f2cee6ec3c33cb7da157adc71048b14610f2e0e0a4f
docker inspect "$IMG" --format '{{json .Config.Entrypoint}} {{.Config.User}}'
# ["java","-cp","@/app/jib-classpath-file","org.hisp.dhis.web.tomcat.Main"] 65534
docker run --rm --entrypoint /bin/sh "$IMG" -c true
# fails: there is no /bin/sh in the image

# The attribute flag, on 2.44 and on 2.43.1:
curl -s -u admin:district https://play.im.dhis2.org/dev/api/schemas/trackedEntityAttribute.json \
  | jq '[.properties[] | select(.name=="confidential")]'
# []
curl -s -u admin:district https://play.im.dhis2.org/stable-2-43-1/api/schemas/trackedEntityAttribute.json \
  | jq -c '[.properties[] | select(.name=="confidential") | {propertyType, required}]'
# [{"propertyType":"BOOLEAN","required":false}]      (2.42.6 the same)
curl -s -u admin:district 'https://play.im.dhis2.org/dev/api/trackedEntityAttributes?fields=id,confidential&pageSize=1'
# only "id": the unknown field is dropped without a word
```

**Expected:** the image either keeps the 2.41 to 2.43 container contract (a shell for a
`CMD-SHELL` healthcheck, JVM settings through `JAVA_OPTS`) or its release notes say it does not.

**Actual:** the image is a Jib build with embedded Tomcat whose entrypoint execs `java` directly,
so no shell healthcheck can ever pass and `JAVA_OPTS` is never expanded; the JVM reads only
`JAVA_TOOL_OPTIONS`. Design change to note, not a defect: `TrackedEntityAttribute.confidential` is
no longer a property on 2.44, and a `fields=` selection naming it is dropped silently, as any
unknown field is.

**Impact:** a compose healthcheck and the heap settings written for 2.41 to 2.43 do not apply to a
2.44 container: the container never reports healthy and runs on the JVM's default heap. Generated
tracked-entity-attribute models for 2.44 lose a field the earlier trees carry.

**Workaround in this repo:** `infra/v44/compose.override.yml` disables the in-container healthcheck
(readiness comes from `make wait` probing `/api/me` from the host) and passes the JVM settings
through `JAVA_TOOL_OPTIONS`. For `confidential`, the v44 tracked-entity-attribute accessor
(`packages/dhis2w-client/src/dhis2w_client/v44/tracked_entity_attributes.py`), the v44 metadata
service and the v44 CLI take no `confidential` argument.

**How to know it's fixed:** the image honours `JAVA_OPTS` and carries a shell, or the 2.44 release
notes document the Jib container contract; nothing is expected to change for `confidential`.

---

## Retest log

Each entry's "Retested on" line records the exact version + revision the
re-run hit, what was checked, and the outcome. Entries that need write
access, custom `dhis.conf`, or a server restart are marked **not retested
against play** — verify locally when a v43 e2e dump exists.

### 2026-10-27 — v42 pin moves to 2.42.7, and the v43 entries without a 2.43.2 status are re-run (local `2.42.7.0` rev `633b694` and `2.43.2.0` rev `13927ae`)

The v42 pin moved from `2.42.6.0` to `2.42.7.0` (rev `633b694`, build `2026-10-20T10:10:33.000`), and
every entry in the file was re-run against it except #133 and #148, which already carried a 2.42.7
line from the stability boots earlier the same day. On v43 the 105 entries the 2026-10-06 run left
without a 2.43.2 status were run against the v43 pin `2.43.2.0` (rev `13927ae`). Each re-run entry
carries a `**Status on 2.42.7 (v42 pin, rev 633b694, 2026-10-27)**` or
`**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-27)**` line under its newest earlier status. The
status table's v42 column now reads 2.42.7, and its 2.43.2 column counts real 2.43.2 verdicts only.
v41 and v44 were not re-run.

How: one local stack per major, restored from the seeded dump, shared by worker batches under their
own prefixes (`W42A` to `W42G`, `W43A` to `W43G`, and `W42K`/`W43K`, `W42T`/`W43T` for the predictor
and tracker-read halves): A the OpenAPI document, B authentication, routes, headers, login and apps,
C1 aggregate data, C2 completeness, analytics, predictors, the scheduler and validation, D1 tracker
import and read parameters, D2 tracker reads, E1 metadata, E2 translations, sharing, maps, messages,
files and the response envelope, F scoped users, G `dhis.conf`, restarts and fresh empty databases.
G ran its `dhis.conf` variants from copies under `reports/dhis2-issues-sweep-2026-10-27/conf-v4{2,3}/`
and ended each stack with `make -C infra up-fresh` on the stock `dhis.conf`. Play `stable-2-42-7`
(rev `633b694`) and `stable-2-43-2` / `play.dhis2.org/2.43` (rev `13927ae`) served as read-only
comparators. Play was GET-only after the v42 metadata batch found that `POST /api/metadata?dryRun=true`
commits (#149): before that rule reached every batch, two `dryRun=true` metadata posts reached play
`stable-2-42-7` (an OAuth2 client with `scopes: "ALL"` for #134, and a `preheatIdentifier=CODE` probe
for #124), both refused with 409 and verified by GET to have stored nothing, and one
`POST /api/predictors/expression/description`, a validator that creates no object. The program-stage
#110 was read by GET on both play channels while this entry was written. Live verifiers:
`test_upstream_bugs.py -m slow` 18 passed, 15 skipped on v42 and 20 passed, 13 skipped on v43, none
failed; `d2w doctor bugs` passed 8 of 8 on both.

**Totals on 2.42.7, 143 entries** (142 from the batches plus the program-stage #110; the #110 pair
counted twice): STILL 97, YES 1 (#134, which now applies to v42), PARTIAL 12, INVERTED 2, FIXED 3,
NOT APPLICABLE 27, INCONCLUSIVE 1.

**Totals on 2.43.2, 104 entries** from the batches: STILL 80, PARTIAL 7, INVERTED 2, FIXED 4, NOT
APPLICABLE 10, INCONCLUSIVE 1. Four more entries gained a 2026-10-27 line from evidence seen in
passing or read on play: #85, #138 and #142 (STILL) and the program-stage #110 (STILL, play database
content).

- **FIXED on 2.42.7:** #13 (new on this release: each outlier endpoint binds the enum its document
  declares, as on 2.43.2); #58 and #99, unchanged from 2.42.6.
- **FIXED on 2.43.2:** #23 (new: the fresh-install single pass imports with no `DataSet.periodType`
  flush error; the only remaining failure on that path is #138); #26, #45 and #58, unchanged from
  2.43.1.
- **Verdicts normalised:** v42 batch results that read "FIXED (absent on v42)" for
  a defect no earlier v42 status recorded (#36, #81, #142, #143, #145) are NOT APPLICABLE, as are the
  "v43-only" lines (#35, #41, #76, #84, #85, #87, #88); #123 is PARTIAL on both majors (the prefix half
  does not apply, the ignored `?path=` filter does).
- **Verdict changed on v42:** #134 not present on 2.42.6, YES on 2.42.7 (title and Observed on now
  name 2.42.7); #121 PARTIAL, not v41-only (a real tracked entity and program with an invented
  organisation unit answer `200 "Ownership transferred"`; title changed); #138 unverified to PARTIAL
  (`periods` imports and is kept on 2.42.7, only the `rawPeriods` drop holds); #19 and the
  program-stage #110 INCONCLUSIVE to STILL; #31 INVERTED to PARTIAL (the endpoint does not bind
  `context`, and the per-predictor validator accepts lowercase aggregators); #12 not retested to
  STILL on CSS evidence; #124 and #141 first confirmed on v42; #146 now reproduced on the local stack.
- **Verdict changed on v43:** #23 FIXED; #143 and #145 first confirmed on v43, so neither is
  2.44-only (titles and Observed on changed); #19, #12 and the program-stage #110 to STILL; #31 to
  PARTIAL; #4 PARTIAL with the minimal block fatal at boot again; #125 NOT APPLICABLE (2.43.1 was
  never probed).
- **Evidence changed, verdict kept:** #4 (on 2.42.7 the minimal block is fatal at boot, naming
  `server.base.url`); #3 and #54 (on 2.43.2 the `audit.aggregate` matrix has no effect; the
  `changelog.aggregate` trigger is the switch, and the `infra/v43/dhis.conf` comment calling
  `DISABLED` the log-nothing sentinel is wrong for that scope, comment correction pending); #116
  (wider on 2.42.7, now `E7145`; title changed); #26 (a scope narrowing does not reach an open session
  on 2.42.7 either); #50 (the 2.42.7 document no longer describes the query-parameter form of
  `POST /api/dataValues`); #125 (the 2.42.7 window is about 20 seconds); #22c (the `sourceType`
  sibling is now refused); #21 (the bracket filter is refused alone and ignored beside another
  filter); #47 (2.43.2 runs the UID regex on 11-character segments); #126 (2.43.2 answers 200 where
  2.43.1 answered 204); #10 (`keyStyle` is a user setting on 2.43.2; the listing regex cannot print
  `applicationTitle`); #12 (a CSS-propagation caveat on the mechanism); #105 (`TrackerEvent` in the
  2.43.2 `E4030`); #119 (the partial commit leaves a category with no options); #138 (on 2.43.2 a map
  view with fixed periods fails a fresh-install bulk import while `importMode=VALIDATE` passes it);
  #24 (fresh 2.42.7 and 2.43.2 installs have no built-in tracked entity type); #137 (the read audit
  ignores `audit.tracker`); #141 (a `PREDICTOR` job naming an absent predictor completes `SUCCESS`);
  #62 (`DATETIME` values are echoed as sent).
- **NOT RETESTED:** on v43 the entries that already carried a 2026-10-06 2.43.2 status kept it (#4h,
  #13, #14, #15, #28, #35, #36, #40, #41, #42, #49, #50, #51, #52, #76, #80, #81, #84, #87, #88, #91,
  #94, #95, #96, #97, #98, #99, #100, #117, #122, #124, #129, #133, #134, #139, #140, #141); on v42
  #133 and #148 kept their earlier 2.42.7 lines. #27 is INCONCLUSIVE on both: the timing failure did
  not reproduce on fresh boots, and the "partial stats" symptom comes from #150. Legs not run: #2's
  organisation unit leg on v42 (only shared seed objects were available), #6's non-superuser leg on
  v43, the soft-deleted removal in #105 and #126 (it acts on every soft-deleted row of a shared
  stack), #4d's key split (needs restarts), #12's zoomed view (needs a visual check).

**New entries:** #149 (`POST /api/metadata?dryRun=true` commits), #150 (`atomicMode` on
`/api/metadata` takes only `ALL` and `NONE` and treats anything else as `ALL`), #151
(`POST /api/predictors/run?predictor=` runs every predictor), #152 (tracker error `args` carry Java
`toString()` dumps and, on 2.42.7, an internal database id), #153 (enrollment attributes plus nested
events refused `E1019` on 2.43.2), #154 (`POST /api/apiToken` drops a supplied `id` and `name`),
#155 (v41/v42 type `DataValueFollowUpRequest.dataElement` as a data set UID), #156 (about ninety
responses typed `{"type":"any"}`), #157 (117 to 122 path keys with a `#operationName` fragment),
#158 (routes forward `X-Forwarded-User` and the caller's `User-Agent`), #159 (2.43.2 cannot boot with
the aggregate changelog on once a database ran with it off), #160 (2.42.7 posts a failed import's
terminal notification at `INFO`), #161 (2.42.7 answers a missing data value with 409 and no code).

**Folded into existing entries rather than numbered:** the array-typed `scopes` that passes the
2.42.7 scope check and the `E1004` / `E4000` split of the `ALL` refusal into #134 (and #117, #96);
`keyStyle` moving to `/api/userSettings` into #10; the `audit.aggregate` finding into #3 and #54; the
fresh-install map period failure into #138 and #23; the `E7638` null rendering on 2.42 into #110;
the missing query-parameter form into #50; the unbound `context` into #31; the `PREDICTOR` job that
succeeds on an absent predictor into #141; the 2.42.7 `E7145` widening into #116; the soft-delete
oddities (an attribute deletes while its program is refused) into #105; the narrowing gap into #26;
the stale play repro into #146 (a local repro added); the shorter staleness window into #125. Not
filed: `/api/auth/enrollDevice` differing between the local and play documents (the local stack's
`dhis.conf` enables OAuth2 dynamic client registration), the local stacks ignoring
`X-Forwarded-Proto` on the login redirect (likely the local proxy configuration), a burst of failed
ad hoc analytics jobs on the v43 stack before the batches began (stack bring-up), and the 2.43.2
event schema names (`TrackerTrackerEvent`, `TrackerSingleEvent`), a codegen note rather than a defect.

**Residue:** none known on either local stack. Each batch deleted what it could and listed the rest
(soft-deleted rows, #2, #87, #105, #118, #127), and the G batch of each major ended with
`make -C infra up-fresh` on the stock `dhis.conf`, which restored the committed seeded dump (1332
organisation units, 502 tracked entities) and with it removed every batch's residue. Nothing was
stored on play.

### 2026-10-06 — v44 re-pin sweep (local `2.44-SNAPSHOT` rev `c48aedc`, with play `dev` rev `1de7caa` for reads)

The v44 preview moved from revision `b732899` to `c48aedc` (`dhis2/core-dev@sha256:4807b025...`, build
2026-10-06T10:02:50.000), and every entry that carried a 2.44 status was re-run against it; each now
has a `**Status on 2.44 (v44 preview, rev c48aedc, 2026-10-06)**` line under its `b732899` one. The
HL7 IG publisher entries (#103, #107, #132) are not DHIS2 and were not re-run. v41 to v43 were not
re-run in this sweep; the v43 move to 2.43.2 has its own entry below.

How: the seeded v44 dump, migrated to the new image by `make dhis2-migrate-e2e-dump`, on one local
stack. Five worker batches shared it under their own `W44A` to `W44E` prefixes (the v41, v43 and v44
sections; the v42 authentication and configuration entries; the rest of v42; the security-audit-scanner
section in two halves), a scoped-user batch ran alone afterwards on a throwaway capture-only user, and
an OpenAPI auditor read the live document (the OpenAPI document section). No `dhis.conf` was edited and
the stack was never restarted. Play `dev` had moved to rev `1de7caa` (build 2026-10-06T11:11:24.000)
by the time of the sweep, so it took reads and the two `dryRun=true` posts whose fixtures exist only
there (#110 `E8032`, #129), and every play verdict names that revision.

**Totals over 140 retested entries** (the #110 pair counted twice): STILL 112, FIXED 11, PARTIAL 6,
NOT RETESTED 6, NOT APPLICABLE 2, INCONCLUSIVE 2, INVERTED 1.

- **FIXED on 2.44:** the same eleven as on `b732899`: #13, #26, #45, #58, #78, #79, #97, #115,
  #116, #121, #125.
- **Verdict changed:** #108 STILL to PARTIAL: the nested events now come back in reverse creation
  order, still not by date and still deaf to `order=`.
- **Evidence changed, verdict kept:** #49 (the document's object-shaped follow-up period is refused
  `400 E8100`, not `409 E2033`); #128 (the `periodType` filter refusal is a new message with no error
  code); #36 (the analytics job runs the event stage last, so the aggregate tables are swapped before
  it aborts); #113 (one refusal reworded); #119 (the three-type sub-bundle deletes two of three); #12
  (the login app is served at `/login/`); #137 (a tracker read writes a `SEARCH` audit row with the
  tracker audit disabled); #142 (the constant generator writes 1166 predictions on this seed); #6
  (a non-superuser's untimely row is refused `E8030` and not counted `ignored`).
- **NOT RETESTED:** #3, #4, #4c, #9 and #54 need a `dhis.conf` change or a restart; #27 needs a fresh
  empty database.

**New entries:** #144 (`GET /api/metadata/dependencies`, new on this build, is documented to answer
`MetadataExportParams`, as seven older export routes are on every major) and #145 (a validation
result's `period` has no identifier, and `period[...]` reads back `{}`).

**Folded into existing entries rather than numbered:** the grant-type refusal worded as a missing
property, the empty grant-type list that registers, and the object-valued `clientSettings` that is
replaced by the defaults into #134; the unstageable `client_credentials` call into #96; the Tomcat
stack trace served to an anonymous `/oauth2/authorize` into #117; the `TrackerEvent` class name in an
`E4030` refusal into #105; the data-set requirement of the tombstone repro into #87; the read engine
of the dropped `programRules` field into #93; the `resource_metadata` URL in `WWW-Authenticate`
into #4h. Held without an entry: aggregate `/api/analytics` answering `rows: []` while `rawData`
returns 296 rows after the failing analytics job (#36), until it is seen after a successful run.

**Residue left on the local stack** (soft-deleted rows block these, #2, #87, #105, #127, #118; the
dump is never rebuilt from a swept stack):

- data elements `W44ADeFut01`, `W44ADePrd01` (1166 predicted values in no data set), `W44BDeAud01`,
  `W44CDe00001`, `W44CDe00002`, `W44EDe00086`, `W44EDe00087`; organisation units `W44COu00001`,
  `W44COu00002`;
- programs `W44DPrg0001`, `W44EPrg0001` (with stage `W44EPst0001`); tracked entity type `W44ETet0105`;
  soft-deleted tracked entities under `W44D` and `W44E`;
- message conversations `SIGzpUKM2cs`, `oVBiBa9xopS` and file resources `rdZy5b2MHzG`, `Z0qTjNLYy86`.

### 2026-10-06 — v43 pin moves to 2.43.2 (local `2.43.2.0` rev `13927ae`)

The v43 pin moved from `2.43.1.0` to `2.43.2.0` (build `2026-10-05T12:32:49.000`). The seeded v43
dump was rebuilt from an empty database on the new image, and every entry below was re-run on a
stack restored from it, one at a time, with objects created under `W43P` prefixes: the OpenAPI
document section (its v43 column now reads `2.43.2`, from the live document plus four fresh boots
for #133), the v43 section, the 2.43.1-scoped group #138 to #142, #81, #96, #97, #117 and the
v43-only aggregate entries #76, #84, #85, #87 and #88. #129 ran as dry runs on play `stable-2-43-2`,
which serves the same revision. The live verifiers ran too (`make test-slow` with
`DHIS2_VERSION=v43`: 53 passed, 13 skipped, none failed), and `d2w doctor bugs` passed its eight
probes. v41, v42 and v44 were not re-run. Each re-run entry carries a
`**Status on 2.43.2 (v43 pin, rev 13927ae, 2026-10-06)**` line and a `2.43.2` tag in the index.

- **Still present on 2.43.2:** #4h (a token minted with `scope=openid` is refused with
  `Invalid mapping claim`, as with `ALL` on 2.43.1), #14, #15, #28, #35, #36, #40, #41, #42, #49, #50, #51, #52, #76, #80,
  #81, #84, #85, #87, #88, #91, #94, #95, #96, #97, #98, #99, #100, #117, #122, #124, #129, #133,
  #138, #139, #140, #141, #142.
- **Fixed on 2.43.2:** #13. `/api/outlierDetection` accepts the `MOD_Z_SCORE` its document
  declares, and `/api/analytics/outlierDetection` keeps `MODIFIED_Z_SCORE`, as on 2.44.
- **New on 2.43.2:** #134. The OAuth2 client registration rules that #134 recorded on 2.44 arrive in
  a v43 patch release: `ALL` is refused as a scope and every client must require PKCE. The v43 tree
  and the seed now register clients the way 2.44 allows, and the entry moved from the v44-specific
  index group to Auth.
- **Narrower on 2.43.2:** #133. Four boots disagree on 11 pointers; the `required` lists of
  `ObjectReport`, `TypeReport`, `Grid` and `MetadataExportParams` and the `outlierDetection` and
  `trackedEntities/query` parameters no longer move. `CategoryOption.aggregationType` still does
  (#95), and the pinned codegen emits one tree from every capture.
- **Not re-run on 2.43.2:** every entry that needs a `dhis.conf` change or a restart (#3, #4, #4b,
  #4c, #9, #54), a fresh empty database (#23, #27), a scoped user (#5, #26), or the rest of the
  v42 and security-audit-scanner sections. Their 2.43.1 verdicts stand as 2.43.1 verdicts.

### 2026-10-01 — 2.43.1 scope of the new v44 entries (local `2.43.1.0` rev `9cbfbf3`)

The five entries the v44 sweep could not scope without a write, #138 to #142, were re-run on a local
`2.43.1` stack restored from the seeded v43 dump. All five reproduce there, so they moved from the
v44 section to the end of the v43 section and out of the `v44-specific` index group. #142 loses its
provisional mark: a predictor over values written through the API moments earlier also reads them as
missing, so the predictor engine is the cause, not the seed. The same run corrects #6: the
2026-09-11 admin refusal of period `209912` on `2.43.1` was `E8023` (#41), and a fresh write shows the
superuser exempt from the open-future-periods check on 2.43.1 as on 2.44 (#139). 2.42.6 stays
unverified for all five.

### 2026-10-01 — v44 preview sweep (local `2.44-SNAPSHOT` rev `b732899` + play `dev`, with play stable 2.43 / 2.42 as comparators)

Every entry of the v41, v42, v43 and security-audit-scanner sections was retested on the v44
preview; the HL7 IG publisher entries (#103, #107, #132) were not, since they are not DHIS2. v41 to
v43 were not re-run: their pins (`2.41.10.0`, `2.42.6.0`, `2.43.1.0`) have not moved since the
2026-09-10/11 sweep, so its verdicts stand, and each entry now carries both in its Index tag.

How: seven worker batches on one local stack. Five split the sections (the v41 and v43 sections;
the v42 authentication and configuration entries; the rest of v42; the security-audit-scanner
section in two halves), each creating its objects under its own `W44<batch>` prefix and deleting
them afterwards. A scoped-user batch ran alone, because it changes a user's organisation-unit scope,
and an OpenAPI auditor read the live `/api/openapi/openapi.json` (the `v44` column of the OpenAPI
document section). A comparator then scoped every new candidate with read-only requests against play
`stable-2-43-1` and `stable-2-42-6`. No `dhis.conf` was edited and the stack was never restarted, so
the entries that need either are **not retested**. Writes went to the local stack only; play `dev`
took reads and two `dryRun=true` posts (#110 `E8032`, #129), whose fixtures exist only in the play
database. Raw evidence stayed in the session scratchpad; the per-entry
`**Status on 2.44 (v44 preview, rev b732899, 2026-10-01)**` lines carry what matters.

Targets:

| target | version | revision | build |
| --- | --- | --- | --- |
| local v44, `dhis2/core-dev@sha256:19303b4f...` (`master`) | `2.44-SNAPSHOT` | `b732899` | 2026-09-24T11:27:43.000 |
| `play.im.dhis2.org/dev` | `2.44-SNAPSHOT` | `b732899` | same build |
| `play.im.dhis2.org/stable-2-43-1` (comparator, read-only) | `2.43.1` | `9cbfbf3` | 2026-08-03T13:25:31.000 |
| `play.im.dhis2.org/stable-2-42-6` (comparator, read-only) | `2.42.6` | `dd8bdbb` | 2026-08-26T14:23:02.000 |

**Totals over 130 retested entries** (the #110 pair counted twice): STILL 103, FIXED 11, PARTIAL 5,
NOT RETESTED 6, NOT APPLICABLE 2, INCONCLUSIVE 2, INVERTED 1.

- **FIXED on 2.44:** #13, #26, #45, #58, #78, #79, #97, #115, #116, #121, #125. Of these, #58, #78
  and #79 were already fixed on 2.43.1, and #26 on 2.41.10 and 2.43.1.
- **PARTIAL:** #4b, #24, #31, #98, #114. **INVERTED:** #111, as on v41 to v43.
- **NOT APPLICABLE:** #39 and #123, both v41 shapes that 2.44 does not share.
- **INCONCLUSIVE:** #23 (needs a fresh install) and #95 (the flip did not reproduce on five boots,
  which does not rule out a low-rate one).
- **NOT RETESTED:** #3, #4, #4c, #9 and #54 need a `dhis.conf` change or a restart; #27 needs a
  fresh empty database.
- **Staged for the first time:** #19, inconclusive since it was written, reproduces now that 500
  validation results were persisted for it.

**New entries:** #134 (OAuth2 registration refuses `ALL` and requires PKCE), #135 (the image has no
shell and ignores `JAVA_OPTS`; `TrackedEntityAttribute.confidential` removed), #136 (Gist-served
list reads with a `gist` key and an `http://` `nextPage`), #138 (a map layer's fixed periods cannot
be written through `/api/metadata`), #139 (a superuser skips the open-future-periods check), #140
(a data value whose data set was deleted cannot be deleted), #141 (predictor run with a UID that
does not exist answers 500), #142 (predictors that read data generate nothing, provisional), all in
the new v44 section; and #137 (`/api/audits/trackedEntity` answers 500 without `trackedEntities`
and ignores paging), filed in the v42 section because it reproduces on `2.42.6`, `2.43.1` and 2.44.
#138, #140, #141 and #142 need a write to scope against 2.43.1 and say so.

**Corrections to earlier text:** #95 and the OpenAPI findings row for #95 said the wire value of
`categoryOption.aggregationType` is always an `AggregationType` such as `SUM`. `GET
/api/categoryOptions?fields=id,aggregationType` omits the property on every category option on
`2.42.6`, `2.43.1` and 2.44; what moves between boots is its declared type. The two codegen comments
that repeated the claim (`spec_patches.py`, `schema_patches.py`) say the same now.

**Folded into existing entries rather than numbered:** the `E2033` refusal of the document's own
`period` shape into #49, the `programStatus` boolean-with-array-default into #133, the absent
`aggregationType` into #95, the POST-time client-settings defaults into #96, the no-credentials
`302` from `/oauth2/token` into #4b, the superuser half of the future-period lever into #6, the
`200` in place of `204` into #126, the digit-first UID `400` into #47, and the backticks around
conflict arguments into #76. Held without an entry: `WWW-Authenticate` on 2.44 advertises
`resource_metadata="<base>/.well-known/oauth-protected-resource"`, and that URL answers `302` to the
login app; scoping it needs a 2.43 stack with the authorization server on. Not recorded: the
analytics job notification that disappeared after a failed run (play `dev` keeps its notifications,
so it looks local), and `includeDescendants=` on `/api/dataValueSets`, which is not a parameter of
that endpoint.

**Residue left on the local stack.** Soft-deleted rows block these objects from deletion (#2, #87,
#105), and removing them needs the instance-wide `softDeleted*Removal` maintenance calls, which no
batch ran mid-sweep so as not to purge another batch's tombstones:

- data elements `W44CDelDE01`, `W44EDe00001` to `W44EDe00004`, `W44FDe00002`, `W44GDe00001`;
- organisation units `W44CDelOU01`, `W44FOu00001`, `W44GSibOu01`;
- programs `W44DProg001`, `W44EPr00001` (with stage `W44EPs00001`); tracked entity types
  `W44ETet0001`, `W44ETet0002`; tracked entity attribute `W44ETea0001`.

Beyond those, two file resources (`rmZZQQSWGGQ`, `hZvqwCdJykw`) cannot be deleted at all (#127), and
two message conversations (`NZshzato5wA`, `izRUo5P1kUc`) left admin's list but still answer `GET`
(#118).

### 2026-09-10/11 — full sweep (local `2.41.10.0` / `2.42.6.0` / `2.43.1.0` + play stable and dev channels)

Every entry, three majors, one major at a time on its rebuilt seed dump (`make dhis2-build-e2e-dump`
from an empty database). Each major ran the automated verifiers first
(`pytest -m slow packages/dhis2w-client/tests/test_upstream_bugs.py`, `d2w doctor bugs`), then the
manual repros in batches by setup class — write, tracker, metadata, fixture-dependent reads, scoped
users, and a read-only batch that also covered that major's two play channels — then a dedicated
OpenAPI audit of the live `/api/openapi/openapi.json`, and last the `dhis.conf` cycles, which need
restarts and so run alone. Config variants were generated **outside** the repository and mounted
through `DHIS2_CONF`, so no tracked file was edited; `systemId` was re-read at the start and the end
of every major's cycles and never changed, so no database was reset mid-sweep. The v41 leg ran after
its pin moved from `2.41.9.1` to `2.41.10.0`, with the v41 codegen tree regenerated and the seed
dump rebuilt against the new image. Raw evidence stayed in the session scratchpad; the per-entry
`**Status (2026-09-11)**` paragraphs carry what matters.

Targets:

| target | version | revision | build |
| --- | --- | --- | --- |
| local v41, `dhis2/core:2.41.10.0` | `2.41.10` | `1a3484f` | 2026-09-08T07:37:45.000 |
| local v42, `dhis2/core:2.42.6.0` | `2.42.6` | `dd8bdbb` | 2026-08-26T14:23:02.000 |
| local v43, `dhis2/core:2.43.1.0` | `2.43.1` | `9cbfbf3` | 2026-08-03T13:25:31.000 |
| `play.im.dhis2.org/stable-2-41-10` | `2.41.10` | `1a3484f` | 2026-09-08T07:37:45.000 |
| `play.im.dhis2.org/stable-2-42-6` | `2.42.6` | `dd8bdbb` | 2026-08-26T14:23:02.000 |
| `play.im.dhis2.org/stable-2-43-1` | `2.43.1` | `9cbfbf3` | 2026-08-03T13:25:31.000 |
| `play.im.dhis2.org/dev-2-41` | `2.41.11-SNAPSHOT` | `a7ae83f` | 2026-09-10T01:41:19.000 |
| `play.im.dhis2.org/dev-2-42` | `2.42.7-SNAPSHOT` | `9ac7446` | 2026-09-10T09:38:38.000 |
| `play.im.dhis2.org/dev-2-43` | `2.43.2-SNAPSHOT` | `a7919c8` | 2026-09-10T00:53:41.000 |

Each play stable channel runs the same release **and the same revision** as its local stack, so a
read-only verdict there is a verdict on the pinned release — which is exactly what makes #45
decisive, since the same revision answers 500 locally and 200 on play.

**Removed from the file (fixed on every supported major):** **#20** (`DELETE /api/options/{uid}` is a
no-op) — the delete answers 200 and the option is gone on `2.41.10`, `2.42.6` and `2.43.1` alike:
`GET` then answers `404`, `filter=code:eq:...` answers `total: 0`, and the owning set's `options` is
`[]`. The v41 carve-out was the last thing holding the entry, and `2.41.10` closed it; the orphan
half (`PUT /api/optionSets/{uid}` with the option omitted only unlinks it) is recorded in
`option_sets.py`'s own comment rather than as an upstream defect. **#43** (`mapView` absent from
`/api/schemas`) — `2.41.10` lists 124 schemas including `mapView`, and `GET
/api/schemas/mapView.json` answers 200 on the local stack, on `stable-2-41-10` and on `dev-2-41`,
which is the entry's own resolution criterion; `2.42.6` and `2.43.1` have listed it since 2026-09.
`MapView` stays hand-written in all three `maps.py` trees so one layer shape spans the majors
whatever a release's `/api/schemas` inventory holds, which each module's docstring now says in its
own words.

**New entries:** #120 (`server.base.url` logged as invalid for a value the message's own rule
allows, and a slashed `iss` against an unslashed `issuer_uri`), #121 (v41 ownership transfer answers
`200 "Ownership transferred"` for objects that do not exist), #122 (the OpenAPI document's
`info.version` reads `2.42` on a 2.43.1 server), #123 (v41 keeps `/api` in `servers[0].url`, and
`?path=` is ignored or silently empty), #124 (`preheatIdentifier=CODE` does not resolve `{"code":
...}` references and names an absent UID), #125 (a top-level `dataSet` key makes later imports
answer `E7644` with a null period, and a new data set is invisible to the open-periods check for
about two minutes), #126 (`/api/maintenance` answers success to any query flag name), #127 (file
resources cannot be deleted through the API).

Smaller observations were folded into the entries they belong to rather than numbered: the `E4001`
missing-space message into #117, the 36-character `OAuth2Client.secret` range into #39,
`/api/audits/trackedEntityDataValue` answering 200 on v41 into #53, the refused
`attributeValues.attribute.id:!null` into #21, v41's `errorCode`-less `409 "Key is not supported"`
into #10, the five routed sharing plurals with no `/api/schemas` entry into #100, `order=notAField`
being accepted into #108, and the v41 map importer emptying a layer's references when
`columns` / `rows` / `filters` are explicit into #114.

**Flips and sharpenings:**

| # | finding |
| --- | --- |
| 4 | The minimal block is no longer fatal on `2.42.6` or `2.43.1`: it boots with zero `ERROR` lines, no `UnsatisfiedDependencyException`, `/api/me` 200 and the whole authorization server mounted. The refusal that remains names the default mapping claim: `Found no matching DHIS2 user for the mapping claim: 'username' with the value: 'null'`. Not applicable on `2.41.10`, which mounts no authorization server at all. |
| 4b | Not applicable on `2.41.10`: there is no 401 to inspect — every form of `/oauth2/token` answers `302` to the login page with an empty body, identical with the server on and off. On v42/v43 unchanged, with `/.well-known/openid-configuration` (302 off, 200 on) making the state detectable. |
| 4c | Inverted, and the entry is rewritten around it. On v42 and v43 the refresh token survives a restart and the access token does not, so "refresh tokens are permanently dead" holds nowhere; `2.41.10` has no embedded keystore at all, mints a one-segment opaque token that survives five container recreates, and issues no refresh token to rotate. |
| 4h | Inverted on `2.42.6` and `2.43.1`, and the entry is rewritten around it: `openId` set to the JWT's `sub`, cleared, and restored all give byte-identical `Invalid mapping claim` refusals, so the `openId` lookup is not the refusing step. |
| 6 | The far-future lever does fire on `2.43.1` after all — a data set with `openFuturePeriods: 0` refuses `209912` with `409` — but as `E8023` with every count zero. The 2026-09-07 reading that it was dead came from the type violation `E8122` standing in for it. |
| 9 | Decisive at last, and it splits: `2.41.10` logs all three `GenericOidcProviderConfigParser` lines and drops the provider to `[]`, while `2.42.6` and `2.43.1` log nothing at all and keep the provider (a token on that boot reaches `Invalid mapping claim`, not `Invalid issuer`). |
| 10 | Sharpened: the refusal for an unsupported key is `409 "Key is not supported: <name>"` with **no `errorCode`** on `2.41.10`, against `404 E1005 "Setting does not exist"` on the later majors. |
| 14 | Half absent on `2.41.10`: every auth-scheme variant declares its Jackson `type` there, and there are four variants rather than five. The missing `discriminator` is uniform. The regression runs forward in version order. |
| 15 | Half absent and half worse on `2.41.10`: `jobParameters` reproduces with 23 variants, and `WebMessage.response` is not a `oneOf` at all but the bare `{"type":"object"}`. |
| 20 | Fixed on `2.41.10` as well, and the entry is out of the file. |
| 21 | The premise moves in both directions. The nested path filters on `2.41.10` and `2.41.11-SNAPSHOT` and is refused on `2.42.6` / `2.43.1`; the bracket form is refused on every channel except the local v43 `/api/options` probe, so that difference tracks the endpoint rather than the release. Added: `attributeValues.attribute.id:!null` is refused while `:eq:<uid>` answers. |
| 26 | Confirmed fixed on `2.41.10` under the strict form of the test — the next request on the stale session is the write itself, `200 imported:1`, no `/api/me` in between. `2.42.6` remains the only major that needs the re-connect. |
| 31 | Inverted on all three, and the entry is rewritten around it: no aggregator spelling parses through `/api/expressions/description`, while the seeded lowercase predictors run. |
| 34 | `2.41.10` drops the `categorys` alias exactly as `2.42.6` and `2.43.1` do, so the entry's "v42 accepted the alias" premise holds on no pinned release. Moved out of the v43-specific Index group. |
| 38 | The withdrawal is complete: `2.41.10` and `2.42.6` also discard `externalAccess:true` at `200 "Access control set"`, and neither live document declares `SharingObject.externalAccess` or `Sharing.external`. Moved out of the v43-specific Index group; the v41 and v42 `SharingBuilder`s are aligned with v43 in this branch. |
| 39 | Sharpened: `secret` is pinned to exactly 36 characters (`409 E4002 "Allowed length range for property secret is [36 to 36]"`), which the entry's own repro does not mention. |
| 42 | The model half cannot exist on v41: the live `2.41.10` document carries no `SystemSettings` and no `DisplayProperty` at all, and the same enum mismatch lands on `UserSettings.analysisDisplayProperty` instead. |
| 43 | Fixed on `2.41.10` (124 schemas with `mapView`, `/api/schemas/mapView.json` 200 on all three v41 channels) and the entry is out of the file. |
| 45 | Deployment-dependent, not version-dependent: the same release **and revision** answers 500 in the API-only container and 200 on play, which mounts the legacy Struts apps. Both halves of the 2026-09-07 status were false. |
| 47 | `2.41.10` answers a clean `404 E1005` for every malformed shape; `2.42.6` and `2.43.1` still answer 405 for a short UID. The entry is a v41-versus-later split, not a release-wide fix. |
| 53 | Sharpened: `/api/audits/trackedEntityDataValue` answers 200 on all three v41 channels where `2.42.6` answers 404. The posture itself stays unverifiable on every major. |
| 56 | One wording settled: the duplicate wrapper is intact on `2.41.10`, and `2.42.6` / `2.43.1` drop the nested selector with no key and no diagnostic. The split is the entry. |
| 58 | The entry's own fix criterion is met on both released majors: probed as an `ALL` holder, `/api/users/twoFactor/summary` and `/api/users/twoFactor` answer 200 with real data. The 403 recorded in 2026-09-07 was play's admin lacking `ALL`. |
| 59 | The volume-reducer half does not hold on these seeds — `sharing.public` narrows 77 to 10 on v41, 78 to 11 on v42, 75 to 8 on v43 — because the seed's default object sharing is private. The unfilterable half is untouched. |
| 62 / 63 | Both reproduce on `2.42.6` and `2.41.10`, so neither is v43-specific; moved out of that Index group. Six identical `dataSetElements` reads gave six orders on v42 and on v41. |
| 72 | Fixed on `2.41.10`: the entity-scoped read with an unenrolled program answers 200 with the full body. The 404 conflation is v42/v43-only, the same difference #106's item-read half records. |
| 75 | Sharpened to three renderings: `2.41.10` leaves the identifier slot empty, `2.42.6` renders the value type, `2.43.1` renders `INTEGER`. |
| 78 / 79 | The 2.42-only scope does not hold: `2.41.10` stores the registration under `dryRun=true` and registers `completed:true` off `completeDate` while every value is refused, exactly as `2.42.6` does. `2.43.1` does neither. |
| 81 | The 2026-09-07 sharpening to "deterministic" does not survive: 20 of 20 virgin periods failed first, and ten others succeeded first try in the same session. `2.41.10` never fails. |
| 84 | `2.41.10` and `2.42.6` do not overwrite — `200 SUCCESS {ignored:1}` with `conflicts: []`. The collision protection exists on those majors and the diagnostic does not. |
| 85 / 87 / 88 | All three meet the entry's own fix criterion on `2.41.10` and `2.42.6` and fail it on `2.43.1`: `imported:1` on a virgin tuple, no tombstone for a `DELETE` of a never-written value, and `deleted:1` for an inline `"deleted": true`. |
| 86 | The aggregate refusal is per-major: `E8120` on `2.43.1`, `E7618` with `object` and `property` populated on `2.42.6` and `2.41.10`. |
| 91 | Leg (a) is v43-only — `2.42.6` and `2.41.10` answer `200 application/json` to every unscoped form. Leg (b) holds on all three, and the document declares no `required` parameter on any major. |
| 95 | State-dependent, not release-dependent: every reachable `2.43.1` reports `CONSTANT` with 21 constants; the `BOOLEAN` reading belongs to an empty Flyway-bootstrapped database, which is what codegen sees. |
| 96 | Drift on both sides: `2.42.6` now answers `500 text/html` on `POST /oauth2/token` after the settings-nulling `PUT`, and on `2.41.10` a registered and an unregistered `client_id` both draw the same login redirect, so `/oauth2/*` is not an OAuth2 surface there at all. |
| 98 | Legs (a) and (b) are v42/v43-only: `2.41.10` declares **and honours** the singular `trackedEntity=`. Leg (c) is flipped everywhere — all three documents declare 37 parameters. Only the generic swallow of an unknown name survives cross-major. |
| 99 | Inverted on `2.41.10` and absent on `2.42.6`; the entry is rewritten as a per-major binder split. v41 binds `ou` and refuses `orgUnit` with the Tomcat page, v42 binds both and answers JSON throughout, v43 binds `orgUnit` and refuses `ou` with the Tomcat page. What v41 does with the bound call became #121. |
| 100 | Counts: 80 routed sharing writes with 24 `shareable: false` on v41 and v42, 79 with 23 on v43; the majors differ by the withdrawn `mapViews` routes. Five routed plurals have no `/api/schemas` entry at all. |
| 102 | v43-only, confirmed: `2.41.10` answers `200 application/json` to all five requests. The Tomcat page the entry quotes only as far as its `<title>` carries `Message: Required parameter 'program' is not present.`, the same words the JSON sibling's `E1003` uses. On `2.42.6` none of it reproduces either: all five requests answer `200 application/json` (each a real paged collection with a `nextPage`), so the entry is v43-only. |
| 105 | Three corrections. The entry's "how to know it's fixed" read passes on `2.41.10` and `2.43.1` for a type a program tracks, so the invisibility there is #106's; on `2.42.6` that read is refused by #116 instead. For an untracked type there is still no read that shows the row on any major. And `2.41.10` declares 18 maintenance flags and honours **both** `softDeletedTrackedEntityRemoval` and `softDeletedTrackedEntityInstanceRemoval`, so the query form now has a spelling portable across all three majors. |
| 106 | Splits: the list half holds on all three, the item-read half is v42/v43-only — `2.41.10` answers 200 by UID before and after a program exists over the type. |
| 108 | Reproduced on `2.41.10` and `2.43.1` on a purpose-built three-event fixture: the nested order matches neither `occurredAt` nor `createdAt` nor a reverse of either, repeats identically, and `&order=notAField:asc` answers `200` rather than refusing. On `2.42.6` the same fixture comes back A, C, B: each major answers its own stable order (v41 B, C, A; v42 A, C, B; v43 C, B, A), none of them `occurredAt` or `createdAt` in either direction, so the nested order is whatever the join emits. |
| 111 | Inverted on all three, and the entry is rewritten around it: no pre-escaped entity exists in any name on any seed, while the literal `<` is stored and served unescaped. |
| 112 | The HTTP code tracks whether any row landed rather than the strategy: `200 WARNING` on `2.43.1`, `409 WARNING` on `2.42.6` and `2.41.10`, all three committing the valid row under `ALL` and `OBJECT` alike. |
| 113 | Nothing is silently dropped on `2.41.10`: it honours all four spelling combinations on tracked entities and enrollments and **refuses** the plural on events outright. The silent-drop half is v42/v43-only. |
| 114 | Path 1 is fixed on `2.41.10` — the metadata bundle answers `200 created: 1` and the layer keeps its references — which is the entry's own fix criterion. Paths 2 and 3 are unchanged on every major. A separate mechanism surfaced: an explicit `columns` / `rows` / `filters` block empties the sibling collections. |
| 117 | Exactly inverted on `2.41.10`, where the JSON-array body is the required shape and the comma strings answer 500; the entry is rewritten to carry both shapes. |

**Confirmed with no change worth a row:** 1, 2, 3, 4d, 4e, 4f, 4g, 5, 11, 13, 16, 17, 18, 18a, 18b,
22c, 28, 29, 30, 35, 36, 40, 41, 46, 48, 49, 50, 51, 52, 54, 55, 60, 61, 65, 66, 67, 68, 69, 70, 71,
73, 74, 76, 77, 80, 82, 83, 89, 90, 92, 93, 94, 97, 101, 104, 109, 115, 116, 118, 119.

**Unchanged in shape but still only half observable:** 24 — the name collision reproduces on every
major, while the fresh-install half needs a database whose `Person` is the built-in `FsgEX4d3Fc5`
rather than the demo `nEenWmSyUEp`.

**Inconclusive on a seeded, long-running stack:** 19 (no instance in reach carries persisted
validation results), 23 and 27 (both need a fresh empty-database bring-up, which no worker in this
sweep may perform), 110 (no orphan program stage exists on any of the three seeds).

**Not retested:** 12 (a visual symptom at browser zoom), 57 (a source reading), 103 and 107 (the HL7
IG publisher, not DHIS2).

**Repros that name fixtures the seed no longer carries** (each batch substituted and said so): the
worker template's own root organisation unit `s46m5MS0hxu` — the seeds' root is `ImspTQPwCqd`
("Sierra Leone", code `OU_525`), while `Prlt0C1RF0s` is the category option combo "Fixed, <1y" —
plus `VrBCGPos001`, `VrBCGInf001`, `VrGImmun001`, `pq2XI5kz2BY` (#76's combo) and the lowercase
`iphinat79uw` (the seed carries `IpHINAT79UW`), none of which exist on the rebuilt v41 and v43
dumps. The ANC stage's real data elements are `DeAncVisNo1`, `DeAncBpSys1` and `DeAncDanger`, and
the programme and stage are `PrAncCare01` / `PsAncVisit1`. Two periods had to move on v41 because
that stack's open-future window reaches `202706`: #6's from `202604` to `202812` and #41's from
`210701` to `202608`.

#### Follow-ups

- Live verifiers still unwritten: #3, #4, #5, #9, #12, #26 and #27 are `TODO: implement live
  verifier`; #23 needs `infra/fixtures/play/full_bundle.json`; #29's verifier is skipped as a
  test-design bug (`/api/metadata` does not accept `<type>:<prop>:<op>:<value>` filters); #19 skips
  for want of persisted validation results; #30 skips when the App Hub has no egress; #36 is
  infra-level only.
- Verifier version targeting leaves most of the suite unrun on any one major: 17 of 33 collected
  tests ran on v41, 16 on v42 and 19 on v43, the rest skipped because they target another major.
  Several of those targets are now wrong — #47, #72, #84, #85, #87 and #88 all split differently
  than the skips assume.
- The #95 verifier has to key off the committed `generated/v43/schemas/category_option.py`, not off
  a live instance: every reachable 2.43.1 reports `CONSTANT`, and `dev-2-43` doing so is the
  tripwire for when the pin moves.
- The #49 verifier must not key on a component name. No `DataValueFollowUpRequestPeriod` component
  exists on any major, so a name-keyed check reads a false fix.
- `infra/scripts/seed/loader.py::seed_play`'s `close()` + `connect()` is now needed for v42 alone
  (#26 is fixed on `2.41.10` and `2.43.1`); it can be narrowed to that major.
- `packages/dhis2w-codegen/src/dhis2w_codegen/spec_patches.py` still names its patch
  `strip-v41-spring-internals` while it fires on all three trees, and the twelve leaked classes it
  strips are a v41 observation. The name should say what it does.
- dhis2w-browser's `examples/client/oidc_playwright_login.py` registers a `playwright_oidc` profile in
  `~/.config/dhis2/profiles.toml` and never removes it, so every run of the example leaves one
  behind.
- `d2w doctor bugs` no longer fails on a supported v41 (the probe floor is 2.41 in this branch), but
  #45 shows that any probe keyed on a version rather than on the instance is testing the wrong
  thing.

### 2026-09-07 — full sweep (local `2.41.9.1` / `2.42.6.0` / `2.43.1.0` + play stable and dev channels)

Every entry, three majors, after the pin bump in PR #765. Each major ran on its rebuilt seed dump
(`make dhis2-build-e2e-dump` from an empty database), one major at a time: the automated
verifiers first (`pytest -m slow packages/dhis2w-client/tests/test_upstream_bugs.py`,
`d2w doctor bugs`), then the manual repros in batches by setup class (write, tracker, metadata,
fixture-dependent reads, scoped users), then the `dhis.conf` cycles (audit keys blanked and
removed, an OIDC typo, the OAuth2 block reduced and switched off, a restart with a live refresh
token). Read-only entries were also run against six play channels. Raw evidence stayed in the
session scratchpad; the per-entry `**Status ... (2026-09-07)**` paragraphs carry what matters.

Targets:

| target | version | revision | build |
| --- | --- | --- | --- |
| local v41, `dhis2/core:2.41.9.1` | `2.41.9.1` | `7a50918` | 2026-08-10T14:20:53Z |
| local v42, `dhis2/core:2.42.6.0` | `2.42.6` | `dd8bdbb` | 2026-08-26T14:23:02Z |
| local v43, `dhis2/core:2.43.1.0` | `2.43.1` | `9cbfbf3` | 2026-08-03T13:25:31Z |
| `play.im.dhis2.org/stable-2-41-9-1` | `2.41.9.1` | `7a50918` | 2026-08-10T14:20:53Z |
| `play.im.dhis2.org/stable-2-42-6` | `2.42.6` | `dd8bdbb` | 2026-08-26T14:23:02Z |
| `play.im.dhis2.org/stable-2-43-1` | `2.43.1` | `9cbfbf3` | 2026-08-03T13:25:31Z |
| `play.im.dhis2.org/dev-2-41` | `2.41.11-SNAPSHOT` | `476e0b6` | 2026-09-07T13:01:42Z |
| `play.im.dhis2.org/dev-2-42` | `2.42.7-SNAPSHOT` | `18f7b70` | 2026-09-07T13:39:05Z |
| `play.im.dhis2.org/dev-2-43` | `2.43.2-SNAPSHOT` | `967481c` | 2026-09-07T14:21:48Z |

The play stable channels run the same revisions the local stacks pin, so a read-only verdict there
is a verdict on the pinned release.

**Removed from the file (fixed on every supported major):** #4a (the `/oauth2/*` 301: the authorization server answers `/oauth2/token` directly on 2.42.6 and 2.43.1, and 2.41.9.1 mounts none), #44 (`POST /api/apiToken` 500 on
2.42.5: the pin is `2.42.6.0`, where the seed creates every token), #64 (`categoryOptionCombos`
order: byte-identical over eight consecutive reads on every channel; the sort in
`dhis2w_fhir.service._option_combo_inputs` stays as a determinism guard, a follow-up decides its
fate).

**New entries:** #114 (2.41.9.1 cannot save a map layer with its references), #115
(`/api/tracker/enrollments` ordered by `createdAt` answers 409 on 2.41.9.x and 2.42.6), #116
(2.42.6 fails a type-scoped tracked entity read with `includeDeleted=true` inside its SQL), #117
(2.42.6 and 2.43.1 drop array-valued OAuth2 client fields silently), #118 (the message
conversation item delete is a no-op), #119 (a multi-type DELETE bundle answers 500).

**Flips and sharpenings:**

| # | finding |
| --- | --- |
| 2 | STILL on all three, verbatim; the organisation unit is blocked as well as the data element; on 2.42.6 the soft-delete leg is period-gated (`E7644`) until the data set is detached. |
| 3 / 54 | Premise confirmed on all three: with every audit and changelog key absent, audit rows are written for create, update and delete, and the data element delete is blocked by `DataValue` (2.41.9.1), `DataValueAudit` (2.42.6.0) or `DataValueChangelog` (2.43.1.0). Blank matrix keys beside `audit.database = off` write none. |
| 4 | With only `oauth2.server.enabled = on`, 2.42.6.0 and 2.43.1.0 fail context initialisation (`OAuth2DynamicClientRegistrationController`) and never answer. With the full block, the minted token's `iss` carries a trailing slash and `/api/*` answers `Invalid mapping claim` with or without the admin's `openId`. Not applicable on 2.41.9.1 (no authorization server). |
| 4a | FIXED on 2.42.6.0 and 2.43.1.0, entry removed: `POST /oauth2/token` (no slash) answers the Spring `{"error":"invalid_grant"}` JSON directly, no 301; the slashed `/oauth2/token/` is now the wrong path and answers DHIS2's generic 401. The client already posts to the unslashed path. Not applicable on 2.41.9.1. |
| 4b | PARTIAL on 2.42.6.0 and 2.43.1.0: the refusal is now JSON, but DHIS2's envelope rather than an OAuth2 error. |
| 4c | PARTIAL on 2.42.6.0 and 2.43.1.0: a refresh token survives a restart (200, new pair); the access token minted before it is refused (`no matching key(s) found`). |
| 4h | Superseded on 2.42.6.0 and 2.43.1.0: the API refuses DHIS2's own token with `Invalid mapping claim` with or without the admin's `openId`; the repo's OAuth2 login stops at the API on these releases. Follow-up. |
| 5 | STILL on all three; `E8011` on 2.43.1, `E7617` on 2.41.9.1 and 2.42.6. |
| 6 | STILL; on 2.43.1 the body says `status: ERROR` and the far-future lever does not fire (a data set with no open future periods accepts 2099), a type violation provokes the 409 instead. |
| 9 | STILL on 2.41.9.1; inconclusive on 2.42.6.0 and 2.43.1.0, whose `/api/loginConfig` lists no provider even with a clean block. |
| 10 | STILL; `applicationTitle`, `keyStyle` and `keyUseCustomLogoFront` have left the `/api/systemSettings` listing on 2.42.6 and 2.43.1. |
| 13 | `MODIFIED_Z_SCORE` answers 200 on every channel now; `MOD_Z_SCORE` still 400. |
| 18b | Bare-UID attachment answers 500 on 2.41.9.1 and 2.42.6, 409 on 2.43.1. |
| 20 | FIXED on v42 from 2.42.6 as well as v43; still v41. `PUT /api/optionSets/{uid}` without the option only unlinks it. Verifier targets v41. |
| 21 | Split by major: 200 on 2.41.9.1, `400 E1003` on 2.42.6 and 2.43.1 (release and snapshot). The bracket form is silently unfiltered on v42/v43. The STATUS banner that called it fixed was wrong; the verifier was an `xfail` swallowing an exception and now asserts the split. |
| 23 | A small single-pass bundle imports cleanly on all three; the entry's own fresh-install repro was not run. |
| 24 / 27 | The name ladder needed no fallback and no metadata post needed a retry on three fresh installs today; neither entry directly observed, neither refuted. |
| 26 | FIXED on 2.41.9.1 and 2.43.1.0 (a stale session sees the new scope on its next request); STILL on 2.42.6.0, where `/api/me` shows the new scope and the write still refuses. |
| 31 | The premise inverted: no aggregator spelling parses through `/api/expressions/description` on any release or channel, `POST` answers 405 on v41 and v42, and the seeded lowercase predictors still run. Verifier reshaped. |
| 35 | STILL, `E8002`; the rebuilt seed has no data element in two data sets, so the ambiguity must be staged. |
| 38 | Unchanged on the wire; the schema drop is no longer channel-keyed, both current releases drop `Sharing.external`. Follow-up: align the v41 and v42 sharing builders with v43. |
| 39 | The refusal moved again on 2.41.9.1: the entry's own body answers 500. |
| 43 | Inverted: `mapView` is absent only on 2.41.9.1 and present on 2.42.6, 2.43.1 and every dev channel. `MapView` is hand-written in every tree. |
| 45 | FIXED on the released 2.41.9.1; still 500 on the `2.41.11` nightly. |
| 46 | 2.41.9.1 relays the hub's body without the proxied URL. |
| 47 | Unchanged: v41 404, v42 and v43 405. |
| 49 | Same defect, the component is now inline. |
| 58 | The `twoFactor` endpoints exist on the released 2.42.6 and 2.43.1 (403 for a user without `ALL`); v41 still 404. |
| 68 | A third `E1079` wording on 2.43.1. |
| 69 | Confirmed on a staged pair; the 2026-08-21 note is discharged. |
| 76 | Divergence confirmed: `E8122` without `object` on 2.43.1, `E7619` with it on 2.41.9.1 and 2.42.6. |
| 78 / 79 | Confirmed on the released 2.42.6.0; not present on 2.43.1.0. |
| 81 | 10 of 10 first attempts fail on 2.43.1 today; the retry always succeeds. |
| 91 | Both halves STILL; the OpenAPI document now declares `program` (not required) and the plural `enrollments`. |
| 95 | `BOOLEAN` on an empty 2.43.1.0 (what codegen sees; today's regen reproduced the committed tree), `CONSTANT` on the seeded release and on play. |
| 96 | STILL, on 2.42.6.0 as well; the seed now deletes and recreates its client. |
| 97 / 102 | v43-only: every v41 and v42 channel answers 200. |
| 98 | Legs (a) and (b) STILL on v42/v43 and absent on v41 (which honours the singular); leg (c) flips, 37 parameters declared. |
| 99 | The parameter split differs per document: v41 `ou`, v42 both, v43 `orgUnit`. |
| 100 | 24 of 80 on v41 and v42 (`pushAnalysis`), 23 of 79 on v43. |
| 105 | The entry's `trackedEntityRemoval` flag runs nothing anywhere; the working flag is `softDeletedTrackedEntityInstanceRemoval` on 2.41.9.1 and `softDeletedTrackedEntityRemoval` on 2.42.6 and 2.43.1, and `/api/maintenance` accepts any flag with 204 or 200. On 2.42.6 the `includeDeleted` read is a 409 (#116). |
| 106 | The item read by UID is 200 on 2.41.9.1, 404 on 2.42.6 and 2.43.1. |
| 110 / 111 | Properties of the play database's content, not of the release; not reproducible on the seed. |
| 112 | Confirmed on the released 2.42.6.0 as well as 2.43.1.0. |
| 113 | Rewritten: on 2.42.6 and 2.43.1 the mode key is `orgUnitMode` everywhere and the organisation unit key is `orgUnits` on tracked entities and enrollments but `orgUnit` on events; the wrong spelling is dropped silently (an unscoped read) on the first two and refused on events. The client and core tracker reads and the fhir-serve polls now send those keys. |

**Confirmed STILL with no change worth a row:** 1, 4d, 4e, 4f, 4g, 11, 14, 15, 16, 17, 18, 18a,
19, 22c, 28, 29, 30, 34, 36, 40, 41, 42, 48, 50, 51, 52, 53, 55, 56, 59, 60, 61, 62, 63, 65, 66,
67, 70, 71, 72, 73, 74, 75, 77, 80, 82, 83, 84, 85, 86, 87, 88, 89, 90, 92, 93, 94, 101, 104,
108, 109.

**Not retested:** 12 (visual), 57 (source reading), 103 and 107 (HL7 IG publisher, not DHIS2).

**Repros that name fixtures the seed no longer carries** (each worker substituted the seed's
objects and said so): `DEancVisit1`, `NORMonthDS1`, `NOROsloProv`, `NORNorway01`,
`NORNordland`, `WQ9mjcYCFJE`, `AttrSnom001` (#1, #6, #13, #19, #21), `MCPQUTHX1Ze`,
`pq2XI5kz2BY`, `F3ogKBuviRA` (#68, #75, #76), `ScTeaAUniq1` / `ScProgAaa01` (#74, #77), and every
`W4c...` artefact of the 2026-08-15 review (#2, #86 to #90, #108). The seed's real objects are
`AtrSNOMED01`, `VrBCGPos001` / `VrBCGInf001` / `VrGImmun001`, `s46m5MS0hxu` / `Prlt0C1RF0s`,
`lZGmxYbs97q` (the one `unique` attribute), `PrAncCare01` / `PsAncVisit1`.

#### Follow-ups

- Align the v41 and v42 `SharingBuilder` with v43 (`external_access`): no pinned release declares `Sharing.external` any more (#38).
- Decide whether `_option_combo_inputs` keeps sorting now that #64 is out of the file.
- `d2w doctor bugs` reports "workspace requires 2.42+" on a supported v41; the probe text in `probes_bugs.py` is stale.
- `/api/loginConfig` lists no OIDC provider on 2.42.6.0 and 2.43.1.0 with the full block; find where the login provider went before #9 can be re-run there.
- Refresh the committed `openapi.json` snapshots from the pinned images (the OAS trees still date from May).
- The nightly `e2e.yml` MCP and CLI integration failures that predate this sweep.

### 2026-08-15 — data-lifecycle review (local `2.43.1`, write/data)

Two parallel reviews against the local stack (`dhis2/core`, `make dhis2-run`, `2.43.1` rev
`9cbfbf3`, admin/district): one on what an update does on every data surface, one on what a
delete does. Both wrote their own throwaway data. Findings filed as #84 through #92.

| #   | finding |
| --- | --- |
| 2   | **[STILL] on `2.43.1`, reproduced verbatim.** `importStrategy=DELETE` on `/api/dataValueSets` soft-deletes; the row survives with its `value`; `DELETE /api/dataElements/{uid}` then answers `409 E4030 "associated with another object: DataValue"`. `DELETE /api/dataSets/{uid}` is unaffected — only the data element is blocked. The demonstration artifact is still on the local stack: data element `W4cDelTest2`, unremovable. |
| 67  | Extended by **#91** — `enrollment=` demands `program` the same way `programStage=` does, with the same Tomcat HTML 400. |

Also observed, and worth recording because they bound what a retest can check: every audit
surface answered empty (`/api/audits/dataValue` `total:0` system-wide, event and
tracked-entity `changeLogs` `[]`), because this stack disables auditing in `infra/v{41,42,43}/dhis.conf`
for the reason #3 and #53 describe; and `/api/tracker/enrollments/{uid}/changeLogs` is a
`404` on `2.43.1` — not a resource at all. The design consequences are in
[the dhis2w-fhir `design/data-lifecycle` page](https://winterop-com.github.io/dhis2w-fhir/design/data-lifecycle/).

### 2026-06-09 — full sweep (dev read-only + real-release write/data, v41/v42/v43)

Two passes: (a) read-only repros against the dev channels; (b) write/data repros against locally-booted
real releases (admin/district, Sierra Leone seed). Config-only (#3/#4/#9/#10), fresh-install (#24/#27),
session (#26), capture-scoped-user (#5), and persisted-validation (#19) entries were not run — they need
setups a seeded stack can't provide.

Targets:

- dev: `play.im.dhis2.org/dev-2-41` (`2.41.9-SNAPSHOT`), `/dev-2-42` (`2.42.6-SNAPSHOT` rev `68de0ef`), `/dev-2-43` (`2.43.1-SNAPSHOT`)
- real (local boots): `2.41.8.1`, `2.42.4.1` (the 2.42.5-specific control for #44 ran on `2.42.5.0`), `2.43.0.0`

Notable changes since the 2026-05-08 sweep:

| #   | finding |
| --- | --- |
| 21  | **v41 diverges:** v41 `2.41.8.1` accepts `filter=attributeValues.value:eq:...` (200); v42/v43 reject it (400 E1003). v42/v43-specific. |
| 31  | **premise is v42-only:** on v41 `2.41.8.1` and v43 `2.43.0.0`, `/api/expressions/description?context=PREDICTOR_GENERATOR` rejects BOTH lowercase `avg()/sum()` AND uppercase — only v42 accepts lowercase. |
| 47 (malformed-UID) | **v41 diverges:** `GET /api/dataElements/<bad-uid>` returns the correct 404 on v41 `2.41.8.1`; v42/v43 return 405. v42/v43-specific. |
| 44  | **Control confirmed 2.42.5-specific:** `POST /api/apiToken` → 201 on `2.42.4.1`, 500 on `2.42.5.0`. |

Confirmed still present (real-release write/data, where run): #2, #6, #11, #16, #17, #18 (all majors); v43
cluster #34, #35 (E8002), #36 (literal `column "yearly" does not exist`), #40 (E1055 wording), #41. Confirmed
FIXED-on-v43 (matching tags): #20 (DELETE removes the option), #23 (small-bundle single-pass import is clean). Read-only
#1/#13/#14/#15/#28/#29/#30/#38/#39/#42/#43 still present on all dev channels.

**Not a bug:** a "nested `fields=foo[bar]` returns empty" symptom seen mid-sweep was a **curl URL-globbing
artifact** (`[...]` is a curl glob range — use `-g` or `%5B%5D`); with `-g` the nested selectors return
correctly on every version. No entry filed.

**Dev-WRITE follow-up (local boots of the dev images `dhis2/core-dev:2.4N`):**

- **v41-dev `2.41.9-SNAPSHOT`:** nothing flipped — #2 / #6 / #11 / #16 / #17 / #18 / #20 all STILL PRESENT (same as the 2.41.8.1 real release); #31 unchanged.
- **v42-dev `2.42.6-SNAPSHOT`:** **#44 FIXED** — `make dhis2-run` against `dhis2/core-dev:2.42` seeds PATs successfully (`POST /api/apiToken` no longer 500s), so a released `2.42.6` will unblock the v42 bump (and the parked mapView bump, #43). The other v42-dev write repros were not run (stopped to free local ports).
- **v43-dev `2.43.1-SNAPSHOT`:** done — nothing flipped vs 2.43.0.0. The cluster #34 / #35 / #36 / #40 / #41 is all STILL PRESENT, #20 still FIXED-on-v43. Analytics still fails to build (#36; `lastAnalyticsTableSuccess`=1970 — see the #36 sharpening). One characterisation note: #18b's bare-UID-attachment rejection is now a clean 409 (was 500); the "must use {id} refs" quirk itself is unchanged.

**Net dev-branch write-bug result:** the only write bug fixed in any dev branch is **#44** (2.42.6-SNAPSHOT). Nothing else flipped on 2.41.9 / 2.42.6 / 2.43.1-SNAPSHOT.

### 2026-05-08 — read-only sweep against play

Targets:

- `play.im.dhis2.org/dev-2-42` — `2.42.5-SNAPSHOT` (rev `4615de9`, build 2026-05-08T17:38:59Z)
- `play.im.dhis2.org/dev-2-43` — `2.43.1-SNAPSHOT` (rev `0e465b5`, build 2026-05-08T16:23:20Z)

| #   | v42                       | v43                       | Notes                                                                                                       |
| --- | ------------------------- | ------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 1   | still present             | still present             | `/api/analytics/rawData` without `.json` returns 404 + Tomcat HTML on both.                                 |
| 2   | not retested against play | not retested against play | Needs DE/OU/DS write + soft-delete cycle.                                                                   |
| 3   | not retested              | not retested              | Requires `dhis.conf` change + server restart.                                                               |
| 4   | not retested              | not retested              | Requires custom `dhis.conf` OAuth2 keys.                                                                    |
| 4a  | not retested              | not retested              | Requires hitting `/oauth2/*` with redirect-following client.                                                |
| 4b  | not retested              | not retested              | Requires deliberately-misconfigured OAuth2 stack.                                                           |
| 4c  | not retested              | not retested              | Requires server restart to observe keystore regeneration.                                                   |
| 4d  | unchanged                 | unchanged                 | Doc/config terminology issue — same on both versions.                                                       |
| 4e  | still present             | still present             | OAS `ApiTokenAuthScheme` body is still `{ token }` only; no `type` discriminator field.                     |
| 4f  | still present             | still present             | OAS `ObjectReport` still uses `uid` (not `id`); `WebMessageResponse` doesn't expose either.                 |
| 4g  | not retested against play | not retested against play | Needs metadata write to verify whitespace handling on `name` / `shortName` / `code`.                        |
| 4h  | not retested              | not retested              | Requires OAuth2-minted JWT for a user with empty `openId`.                                                  |
| 5   | not retested against play | not retested against play | Needs OU write under a capture-scoped user.                                                                 |
| 6   | not retested against play | not retested against play | Needs bulk `dataValueSets` POST with mixed conflicts.                                                       |
| 9   | not retested              | not retested              | Requires custom `dhis.conf` OIDC keys.                                                                      |
| 10  | unchanged                 | unchanged                 | `keyApplicationTitle` / `applicationIntro` / `applicationFooter` still 404; `loginPopup` / `keyApplicationFooter` still 200. Same inconsistent prefixing. |
| 11  | not retested against play | not retested against play | Needs custom logo upload + flag toggle.                                                                     |
| 12  | not retested              | not retested              | CSS/UI bug — needs browser-level inspection.                                                                |
| 13  | still present             | **changed**               | OAS `OutlierDetectionAlgorithm` still lists `MOD_Z_SCORE` on both. On v42 GET with `algorithm=MOD_Z_SCORE` returns 400 and `algorithm=MODIFIED_Z_SCORE` returns 409. On v43 the runtime now **accepts** `MODIFIED_Z_SCORE` (200) while still rejecting the OAS-emitted `MOD_Z_SCORE` (400) — divergence between OAS and runtime is now stronger on v43. |
| 14  | still present             | still present             | OAS `Route.auth` is still an undiscriminated `oneOf`; the auth-scheme classes still have no `type` field. The codegen `auth-scheme-discriminators` spec-patch is still required. |
| 15  | still present             | still present             | OAS `JobConfiguration.jobParameters` and `WebMessage.response` are still undiscriminated `oneOf`s.          |
| 16  | not retested against play | not retested against play | Needs `POST /api/documents` write.                                                                          |
| 17  | not retested against play | not retested against play | Needs `POST /api/messageConversations` write.                                                               |
| 18  | not retested against play | not retested against play | Needs message reply / `send` write.                                                                         |
| 19  | not testable on play      | not testable on play      | Both play instances have zero `validationResults` rows to query.                                            |
| 20  | not retested against play | not retested against play | Needs option create + delete.                                                                               |
| 22c | not retested against play | not retested against play | Needs metadata bundle import.                                                                               |
| 23  | not retested against play | not retested against play | Needs DataSet + dependencies in one bundle.                                                                 |
| 24  | not retested against play | not retested against play | Needs metadata import into a fresh DHIS2.                                                                   |
| 26  | not retested              | not retested              | Needs scope change + re-login session.                                                                      |
| 27  | not retested              | not retested              | Only observable seconds after a fresh-install boot.                                                         |
| 28  | still present             | still present             | OAS `RelativePeriods` is still 45 boolean properties (not an enum).                                         |
| 30  | still present             | still present             | `/api/appHub` still returns `versions[*].created` and `last_updated` as epoch-millis integers.              |
| 31  | not retested against play | not retested against play | Needs predictor create with uppercase aggregator.                                                           |

**Summary** (read-only repros only):

- **7 still reproduce identically** on both versions: 1, 4e, 4f, 14, 15, 28, 30.
- **1 changed shape on v43**: 13 — runtime now accepts `MODIFIED_Z_SCORE` while OAS still emits `MOD_Z_SCORE`.
- **2 inconclusive on play**: 10 (mixed 200/404 response, repro inconclusive without write), 11 (read shows flag default; full repro needs upload).
- **The rest were not retested against play**: every bug requiring write access, custom `dhis.conf`, an OAuth2-minted token, a fresh install, or a browser session. Verify locally on a writable v43 stack.

### 2026-05-15 — v41 OAS shape sweep against play

Targets:

- `play.im.dhis2.org/dev-2-41` — `2.41.9-SNAPSHOT` (rev `7c66651`, build 2026-05-15T01:01:46Z)

| #   | v41                                | Notes                                                                                                                                                                                                                                                                       |
| --- | ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 13  | still present (schema relocated)   | `OutlierDetectionAlgorithm` standalone schema is absent from v41; the enum is inlined on `OutlierDetectionMetadata.properties.algorithm` and still lists `{Z_SCORE, MIN_MAX, MOD_Z_SCORE, INVALID_NUMERIC}`. Runtime mismatch is unchanged; only the OAS layout moved.       |
| 14  | partial (type field, no parent)    | Each `*AuthScheme` schema now has a `type: {type: string}` property, but `Route.auth` is still a bare `oneOf` with no `discriminator` block. springdoc projected half the Jackson info; codegen still has to synthesise the discriminator. Spec-patch stays.                |
| 15  | worse (response is `{type: object}`) | `WebMessage.response` collapsed to a fully opaque `{"type": "object"}` — no oneOf, no enum, strictly less info than v42/v43. `JobConfiguration.jobParameters` is unchanged (bare `oneOf`, no discriminator). The `dict[str, Any]` flatten + typed accessors are still required. |

**Summary:** none of the three flips on the v41 nightly indicate an upstream fix that lets us drop a workaround. The verifier tests for #13/#14/#15 were over-specified to the v42/v43 OAS layout; the rewrite in this commit set asserts on the load-bearing symptom (does the codegen workaround still need to fire?) rather than the exact internal schema names.

### 2026-05-15 — v41 write-path sweep against local stack

Targets:

- local `dhis2/core:2.41.8.1` stack booted via `make -C infra up-seeded DHIS2_VERSION=v41`, dump-seeded from `infra/v41/dump.sql.gz`.

| #   | v41                                | Notes                                                                                                                                                                                                                                                                                                                |
| --- | ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2   | still present (test-setup bug)     | The bug itself wasn't reached on the v41 nightly — the test's `dataSetElements:!empty` filter is rejected by v41 with `400 E1003 "`!empty` is not a valid operator."`. v42/v43 still accept the operator. Fix: filter client-side after fetching a small page (cross-version-safe).                                  |
| 10  | error code drift (404 -> 409)      | The loginConfig field-name mismatch is unchanged — `POST /api/systemSettings/applicationIntroduction` is still rejected. v42/v43 return `404 "Setting does not exist" E1005`; v41 now returns `409 "Key is not supported"`. Same load-bearing symptom; verifier accepts either rejection code.                       |
| 39  | now rejects loudly (409 E4000)     | v41 `2.41.8.1` rejects the v42-shape `clientId` body with `409 "Missing required property cid" E4000` instead of silently persisting with empty `cid`. Underlying wire-shape divergence (v41 needs `cid`, v42+ uses `clientId`) is unchanged, so the codegen workaround (v41 register emits `cid` not `clientId`) stays. |

**Summary:** all three write-bound flips are noise in the verifier shape, not workaround-dropping upstream fixes. Verifier rewrites in this commit set make each assert on the load-bearing symptom (cross-version operator avoidance for #2; multi-code rejection acceptance for #10; both 409 and silent-drop accepted as v41 incompatibility for #39).
