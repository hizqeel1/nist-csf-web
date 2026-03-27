from __future__ import annotations

import statistics
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Any


CSF_CORE: Dict[str, Dict[str, Any]] = {
    "GV": {
        "name": "Govern",
        "categories": {
            "GV.OC": {
                "name": "Organizational Context",
                "subcategories": {
                    "GV.OC-01": "The organizational mission is understood and informs cybersecurity risk management",
                    "GV.OC-02": "Internal and external stakeholders are understood and considered",
                    "GV.OC-03": "Legal, regulatory, and contractual requirements regarding cybersecurity are understood and managed",
                    "GV.OC-04": "Critical objectives, capabilities, and services that external stakeholders depend on are understood and communicated",
                    "GV.OC-05": "Outcomes, capabilities, and services that the organization depends on are understood and communicated",
                },
            },
            "GV.RM": {
                "name": "Risk Management Strategy",
                "subcategories": {
                    "GV.RM-01": "Risk management objectives are established and agreed to by organizational stakeholders",
                    "GV.RM-02": "Risk appetite and risk tolerance statements are established, communicated, and maintained",
                    "GV.RM-03": "Cybersecurity risk management activities and outcomes are included in enterprise risk management processes",
                    "GV.RM-04": "Strategic direction that describes appropriate risk response options is established and communicated",
                    "GV.RM-05": "Lines of communication across the organization are established for cybersecurity risks",
                    "GV.RM-06": "A standardized method for calculating, documenting, categorizing, and prioritizing cybersecurity risks is established",
                    "GV.RM-07": "Strategic opportunities are characterized and included in organizational cybersecurity risk discussions",
                },
            },
            "GV.SC": {
                "name": "Cybersecurity Supply Chain Risk Management",
                "subcategories": {
                    "GV.SC-01": "A cybersecurity supply chain risk management program, strategy, objectives, policies, and processes are established",
                    "GV.SC-04": "Suppliers are known and prioritized by criticality",
                    "GV.SC-05": "Requirements to address cybersecurity risks in supply chains are established and integrated into contracts",
                    "GV.SC-07": "Supplier and third-party risks are understood, recorded, prioritized, assessed, responded to, and monitored",
                    "GV.SC-08": "Relevant suppliers and other third parties are included in incident planning, response, and recovery activities",
                },
            },
        },
    },
    "ID": {
        "name": "Identify",
        "categories": {
            "ID.AM": {
                "name": "Asset Management",
                "subcategories": {
                    "ID.AM-01": "Inventories of hardware managed by the organization are maintained",
                    "ID.AM-02": "Inventories of software, services, and systems managed by the organization are maintained",
                    "ID.AM-03": "Representations of authorized network communication and data flows are maintained",
                    "ID.AM-04": "Inventories of services provided by suppliers are maintained",
                    "ID.AM-05": "Assets are prioritized based on classification, criticality, resources, and impact on the mission",
                    "ID.AM-07": "Inventories of data and corresponding metadata are maintained",
                    "ID.AM-08": "Systems, hardware, software, services, and data are managed throughout their life cycles",
                },
            },
            "ID.RA": {
                "name": "Risk Assessment",
                "subcategories": {
                    "ID.RA-01": "Vulnerabilities in assets are identified, validated, and recorded",
                    "ID.RA-02": "Cyber threat intelligence is received from information sharing forums and sources",
                    "ID.RA-03": "Internal and external threats are identified and recorded",
                    "ID.RA-04": "Potential impacts and likelihoods of threats exploiting vulnerabilities are identified and recorded",
                    "ID.RA-05": "Threats, vulnerabilities, likelihoods, and impacts are used to understand inherent risk and inform risk response prioritization",
                    "ID.RA-06": "Risk responses are chosen, prioritized, planned, tracked, and communicated",
                    "ID.RA-07": "Changes and exceptions are managed, assessed for risk impact, recorded, and tracked",
                    "ID.RA-08": "Processes for receiving, analyzing, and responding to vulnerability disclosures are established",
                    "ID.RA-09": "The authenticity and integrity of hardware and software are assessed prior to acquisition and use",
                    "ID.RA-10": "Critical suppliers are assessed prior to acquisition",
                },
            },
            "ID.IM": {
                "name": "Improvement",
                "subcategories": {
                    "ID.IM-01": "Improvements are identified from evaluations",
                    "ID.IM-02": "Improvements are identified from security tests and exercises",
                    "ID.IM-03": "Improvements are identified from execution of operational processes, procedures, and activities",
                    "ID.IM-04": "Incident response plans and other cybersecurity plans that affect operations are established, communicated, maintained, and improved",
                },
            },
        },
    },
    "PR": {
        "name": "Protect",
        "categories": {
            "PR.AA": {
                "name": "Identity Management, Authentication, and Access Control",
                "subcategories": {
                    "PR.AA-01": "Identities and credentials for authorized users, services, and hardware are managed",
                    "PR.AA-03": "Users, services, and hardware are authenticated",
                    "PR.AA-05": "Access permissions, entitlements, and authorizations are defined, managed, enforced, and reviewed",
                    "PR.AA-06": "Physical access to assets is managed, monitored, and enforced commensurate with risk",
                },
            },
            "PR.AT": {
                "name": "Awareness and Training",
                "subcategories": {
                    "PR.AT-01": "Personnel are provided with awareness and training for general tasks",
                    "PR.AT-02": "Individuals in specialized roles are provided with awareness and training",
                },
            },
            "PR.DS": {
                "name": "Data Security",
                "subcategories": {
                    "PR.DS-01": "The confidentiality, integrity, and availability of data-at-rest are protected",
                    "PR.DS-02": "The confidentiality, integrity, and availability of data-in-transit are protected",
                    "PR.DS-10": "The confidentiality, integrity, and availability of data-in-use are protected",
                    "PR.DS-11": "Backups of data are created, protected, maintained, and tested",
                },
            },
            "PR.PS": {
                "name": "Platform Security",
                "subcategories": {
                    "PR.PS-01": "Configuration management practices are established and applied",
                    "PR.PS-02": "Software is maintained, replaced, and removed commensurate with risk",
                    "PR.PS-03": "Hardware is maintained, replaced, and removed commensurate with risk",
                    "PR.PS-04": "Log records are generated and made available for continuous monitoring",
                    "PR.PS-05": "Installation and execution of unauthorized software are prevented",
                    "PR.PS-06": "Secure software development practices are integrated and monitored",
                },
            },
            "PR.IR": {
                "name": "Technology Infrastructure Resilience",
                "subcategories": {
                    "PR.IR-01": "Networks and environments are protected from unauthorized logical access and usage",
                    "PR.IR-02": "Technology assets are protected from environmental threats",
                    "PR.IR-03": "Mechanisms are implemented to achieve resilience requirements in normal and adverse situations",
                    "PR.IR-04": "Adequate resource capacity to ensure availability is maintained",
                },
            },
        },
    },
    "DE": {
        "name": "Detect",
        "categories": {
            "DE.CM": {
                "name": "Continuous Monitoring",
                "subcategories": {
                    "DE.CM-01": "Networks and network services are monitored to find potentially adverse events",
                    "DE.CM-02": "The physical environment is monitored to find potentially adverse events",
                    "DE.CM-03": "Personnel activity and technology usage are monitored to find potentially adverse events",
                    "DE.CM-06": "External service provider activities and services are monitored",
                    "DE.CM-09": "Computing hardware and software, runtime environments, and their data are monitored",
                },
            },
            "DE.AE": {
                "name": "Adverse Event Analysis",
                "subcategories": {
                    "DE.AE-02": "Potentially adverse events are analyzed to better understand associated activities",
                    "DE.AE-03": "Information is correlated from multiple sources",
                    "DE.AE-04": "The estimated impact and scope of adverse events are understood",
                    "DE.AE-06": "Information on adverse events is provided to authorized staff and tools",
                    "DE.AE-07": "Cyber threat intelligence and other contextual information are integrated into analysis",
                    "DE.AE-08": "Incidents are declared when adverse events meet the defined incident criteria",
                },
            },
        },
    },
    "RS": {
        "name": "Respond",
        "categories": {
            "RS.MA": {
                "name": "Incident Management",
                "subcategories": {
                    "RS.MA-01": "The incident response plan is executed in coordination with relevant third parties once an incident is declared",
                    "RS.MA-02": "Incident reports are triaged and validated",
                    "RS.MA-03": "Incidents are categorized and prioritized",
                    "RS.MA-04": "Incidents are escalated or elevated as needed",
                    "RS.MA-05": "The criteria for initiating incident recovery are applied",
                },
            },
            "RS.AN": {
                "name": "Incident Analysis",
                "subcategories": {
                    "RS.AN-03": "Analysis is performed to establish what has taken place during an incident and the root cause",
                    "RS.AN-06": "Actions performed during an investigation are recorded, and records integrity and provenance are preserved",
                    "RS.AN-07": "Incident data and metadata are collected, and integrity and provenance are preserved",
                    "RS.AN-08": "An incident's magnitude is estimated and validated",
                },
            },
            "RS.CO": {
                "name": "Incident Response Reporting and Communication",
                "subcategories": {
                    "RS.CO-02": "Internal and external stakeholders are notified of incidents",
                    "RS.CO-03": "Information is shared with designated internal and external stakeholders",
                },
            },
            "RS.MI": {
                "name": "Incident Mitigation",
                "subcategories": {
                    "RS.MI-01": "Incidents are contained",
                    "RS.MI-02": "Incidents are eradicated",
                },
            },
        },
    },
    "RC": {
        "name": "Recover",
        "categories": {
            "RC.RP": {
                "name": "Incident Recovery Plan Execution",
                "subcategories": {
                    "RC.RP-01": "The recovery portion of the incident response plan is executed once initiated",
                    "RC.RP-02": "Recovery actions are selected, scoped, prioritized, and performed",
                    "RC.RP-03": "The integrity of backups and restoration assets is verified before use",
                    "RC.RP-04": "Critical mission functions and cybersecurity risk management are considered to establish post-incident operational norms",
                    "RC.RP-05": "The integrity of restored assets is verified, systems and services are restored, and normal operating status is confirmed",
                    "RC.RP-06": "The end of incident recovery is declared and documentation is completed",
                },
            },
            "RC.CO": {
                "name": "Incident Recovery Communication",
                "subcategories": {
                    "RC.CO-03": "Recovery activities and progress are communicated to designated internal and external stakeholders",
                    "RC.CO-04": "Public updates on incident recovery are shared using approved methods and messaging",
                },
            },
        },
    },
}


@dataclass
class AssessmentRecord:
    current: int = 0
    target: int = 3
    importance: int = 3
    evidence: List[str] = field(default_factory=list)
    owner: str = "Unassigned"
    notes: str = ""

    def validate(self) -> None:
        for field_name in ("current", "target", "importance"):
            value = getattr(self, field_name)
            if not isinstance(value, int) or value < 0 or value > 5:
                raise ValueError(f"{field_name} must be an integer between 0 and 5")


@dataclass
class GapResult:
    subcategory_id: str
    title: str
    function_id: str
    function_name: str
    category_id: str
    category_name: str
    current: int
    target: int
    gap: int
    importance: int
    weighted_priority: int
    owner: str
    evidence_count: int
    status: str
    recommendation: str


class NISTCSFAutomationEngine:
    def __init__(self, csf_core: Dict[str, Dict[str, Any]]) -> None:
        self.csf_core = csf_core

    def flatten_core(self) -> List[Dict[str, str]]:
        rows = []
        for function_id, function_data in self.csf_core.items():
            for category_id, category_data in function_data["categories"].items():
                for subcategory_id, description in category_data["subcategories"].items():
                    rows.append({
                        "function_id": function_id,
                        "function_name": function_data["name"],
                        "category_id": category_id,
                        "category_name": category_data["name"],
                        "subcategory_id": subcategory_id,
                        "description": description,
                    })
        return rows

    def default_assessment_template(self) -> Dict[str, Dict[str, Any]]:
        template = {}
        for item in self.flatten_core():
            template[item["subcategory_id"]] = {
                "current": 0,
                "target": 3,
                "importance": 3,
                "evidence": [],
                "owner": "Unassigned",
                "notes": "",
            }
        return template

    def create_sample_assessment(self) -> Dict[str, Dict[str, Any]]:
        template = self.default_assessment_template()
        sample_updates = {
            "GV.RM-01": {"current": 2, "target": 4, "importance": 5, "owner": "CISO", "evidence": ["risk_charter_v1.pdf"]},
            "GV.RM-02": {"current": 1, "target": 4, "importance": 5, "owner": "Risk Committee"},
            "GV.SC-04": {"current": 2, "target": 4, "importance": 4, "owner": "Vendor Risk Team", "evidence": ["supplier_inventory.xlsx"]},
            "ID.AM-01": {"current": 3, "target": 4, "importance": 5, "owner": "Infrastructure Team", "evidence": ["cmdb_export.csv"]},
            "ID.RA-01": {"current": 3, "target": 4, "importance": 5, "owner": "Vulnerability Management", "evidence": ["tenable_report.pdf"]},
            "PR.AA-05": {"current": 2, "target": 5, "importance": 5, "owner": "IAM Team"},
            "PR.DS-11": {"current": 3, "target": 5, "importance": 5, "owner": "Backup Team"},
            "PR.PS-04": {"current": 2, "target": 5, "importance": 5, "owner": "SOC"},
            "DE.CM-01": {"current": 2, "target": 5, "importance": 5, "owner": "SOC"},
            "DE.AE-03": {"current": 1, "target": 4, "importance": 5, "owner": "SOC"},
            "RS.MA-01": {"current": 2, "target": 4, "importance": 5, "owner": "IR Team"},
            "RC.RP-03": {"current": 1, "target": 4, "importance": 5, "owner": "DR Team"},
        }
        for sid, update in sample_updates.items():
            if sid in template:
                template[sid].update(update)
        return template

    def normalize_assessment(self, raw_assessment: Dict[str, Dict[str, Any]]) -> Dict[str, AssessmentRecord]:
        normalized = {}
        for item in self.flatten_core():
            sid = item["subcategory_id"]
            raw = raw_assessment.get(sid, {})
            record = AssessmentRecord(
                current=int(raw.get("current", 0)),
                target=int(raw.get("target", 3)),
                importance=int(raw.get("importance", 3)),
                evidence=list(raw.get("evidence", [])),
                owner=str(raw.get("owner", "Unassigned")),
                notes=str(raw.get("notes", "")),
            )
            record.validate()
            normalized[sid] = record
        return normalized

    def recommend_action(self, subcategory_id: str, current: int, target: int, importance: int) -> str:
        gap = target - current
        if gap <= 0:
            return "Maintain current controls, continue monitoring, and collect stronger evidence."

        recommendations = {
            "GV": "Define governance ownership, policies, risk criteria, and executive reporting cadence.",
            "ID": "Improve asset visibility, risk assessments, lifecycle records, and gap tracking.",
            "PR": "Strengthen preventive safeguards, access control, hardening, training, and data protection.",
            "DE": "Improve monitoring coverage, telemetry quality, alert correlation, and detection use cases.",
            "RS": "Formalize incident playbooks, escalation, communications, and investigation workflows.",
            "RC": "Strengthen recovery plans, restoration validation, and stakeholder recovery communications.",
        }

        prefix = subcategory_id.split(".")[0]
        base = recommendations.get(prefix, "Implement control improvements and validate effectiveness.")

        if importance >= 4 or gap >= 3:
            return f"HIGH PRIORITY: {base}"
        return base

    def compute_gap_results(self, assessment: Dict[str, AssessmentRecord]) -> List[GapResult]:
        results = []
        core_rows = {row["subcategory_id"]: row for row in self.flatten_core()}

        for sid, record in assessment.items():
            meta = core_rows[sid]
            gap = max(record.target - record.current, 0)
            weighted_priority = gap * record.importance

            if gap == 0:
                status = "At Target"
            elif record.current == 0:
                status = "Not Started"
            else:
                status = "In Progress"

            results.append(
                GapResult(
                    subcategory_id=sid,
                    title=meta["description"],
                    function_id=meta["function_id"],
                    function_name=meta["function_name"],
                    category_id=meta["category_id"],
                    category_name=meta["category_name"],
                    current=record.current,
                    target=record.target,
                    gap=gap,
                    importance=record.importance,
                    weighted_priority=weighted_priority,
                    owner=record.owner,
                    evidence_count=len(record.evidence),
                    status=status,
                    recommendation=self.recommend_action(sid, record.current, record.target, record.importance),
                )
            )

        results.sort(key=lambda x: (x.weighted_priority, x.gap, x.importance), reverse=True)
        return results

    def function_summary(self, gap_results: List[GapResult]) -> Dict[str, Dict[str, Any]]:
        grouped: Dict[str, List[GapResult]] = {}
        for item in gap_results:
            grouped.setdefault(item.function_id, []).append(item)

        summary = {}
        for function_id, items in grouped.items():
            currents = [x.current for x in items]
            targets = [x.target for x in items]
            gaps = [x.gap for x in items]

            summary[function_id] = {
                "function_name": items[0].function_name,
                "avg_current": round(statistics.mean(currents), 2) if currents else 0,
                "avg_target": round(statistics.mean(targets), 2) if targets else 0,
                "avg_gap": round(statistics.mean(gaps), 2) if gaps else 0,
                "subcategories": len(items),
                "at_target": sum(1 for x in items if x.gap == 0),
                "not_started": sum(1 for x in items if x.current == 0),
                "high_priority_items": sum(1 for x in items if x.weighted_priority >= 8),
            }

        return summary

    def estimate_tier(self, gap_results: List[GapResult]) -> Dict[str, Any]:
        if not gap_results:
            return {"tier": 1, "label": "Partial", "reason": "No assessment data"}

        avg_current = statistics.mean([x.current for x in gap_results])
        governance_items = [x.current for x in gap_results if x.function_id == "GV"]
        governance_avg = statistics.mean(governance_items) if governance_items else 0
        evidence_ratio = sum(1 for x in gap_results if x.evidence_count > 0) / len(gap_results)

        if avg_current >= 4.2 and governance_avg >= 4.0 and evidence_ratio >= 0.80:
            return {"tier": 4, "label": "Adaptive", "reason": "High maturity, strong governance, and evidence-rich implementation."}
        if avg_current >= 3.2 and governance_avg >= 3.0 and evidence_ratio >= 0.55:
            return {"tier": 3, "label": "Repeatable", "reason": "Processes appear defined and repeatable with meaningful evidence coverage."}
        if avg_current >= 2.0:
            return {"tier": 2, "label": "Risk Informed", "reason": "Risk-informed practices are present, but not consistently repeatable across the organization."}
        return {"tier": 1, "label": "Partial", "reason": "Practices appear ad hoc or inconsistently implemented."}

    def generate_report(self, assessment: Dict[str, AssessmentRecord]) -> Dict[str, Any]:
        gap_results = self.compute_gap_results(assessment)
        function_summary = self.function_summary(gap_results)
        tier = self.estimate_tier(gap_results)

        overall = {
            "avg_current": round(statistics.mean([x.current for x in gap_results]), 2) if gap_results else 0,
            "avg_target": round(statistics.mean([x.target for x in gap_results]), 2) if gap_results else 0,
            "avg_gap": round(statistics.mean([x.gap for x in gap_results]), 2) if gap_results else 0,
            "total_subcategories": len(gap_results),
            "at_target": sum(1 for x in gap_results if x.gap == 0),
            "not_started": sum(1 for x in gap_results if x.current == 0),
            "high_priority_items": sum(1 for x in gap_results if x.weighted_priority >= 8),
        }

        return {
            "overall_summary": overall,
            "tier_estimate": tier,
            "function_summary": function_summary,
            "top_actions": [asdict(x) for x in gap_results[:15]],
            "full_gap_register": [asdict(x) for x in gap_results],
        }