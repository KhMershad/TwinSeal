
"""
TwinSeal - Synthetic Health-Data Lifecycle Demonstrator
========================================================

Purpose:
    Demonstrate a simplified digital health-twin lifecycle using
    entirely synthetic data.

The demonstration illustrates:
    1. Generation of a synthetic patient health profile.
    2. Derivation of a health-related indicator.
    3. Recording of data-processing provenance.
    4. Successive disclosures to different recipients.
    5. Recipient-specific inferences based on prior knowledge
       and previously disclosed information.

IMPORTANT RESEARCH SCOPE:
    This is an illustrative preliminary demonstrator.
    It does NOT implement:
        - A complete privacy-capsule mechanism.
        - Cryptographically enforced authorization.
        - An adaptive AI authorization agent.
        - A validated privacy-exposure estimator.
        - A clinical risk-prediction model.
        - Verifiable evidence completeness.

    The inference rules are deliberately simple and illustrative.
    They are not medical advice or clinical decision criteria.

Requirements:
    Python 3.10+
    Standard library only.

Execution:
    python examples/synthetic_lifecycle_demo.py
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any


# ============================================================
# Demonstration configuration
# ============================================================

PROJECT_NAME = "TwinSeal"

# A fixed timestamp makes the demonstration reproducible.
DEMO_START_TIME = datetime(
    2026, 1, 15, 9, 0, 0, tzinfo=timezone.utc
)

# All values below are fictional.
SYNTHETIC_PATIENT_ID = "SYNTHETIC_PATIENT_001"


# ============================================================
# Data structures
# ============================================================

@dataclass
class ProvenanceEvent:
    """Represents a processing or disclosure event."""

    event_id: str
    operation: str
    timestamp: datetime
    description: str
    source: str
    destination: str

    def display(self) -> None:
        print(f"\n  Event:       {self.event_id}")
        print(f"  Operation:   {self.operation}")
        print(f"  Timestamp:   {self.timestamp.isoformat()}")
        print(f"  Source:      {self.source}")
        print(f"  Destination: {self.destination}")
        print(f"  Description: {self.description}")


@dataclass
class Recipient:
    """
    Represents a recipient of health information.

    prior_knowledge represents information the recipient already
    possesses independently of the current disclosures.

    received_information accumulates information disclosed during
    this demonstration.
    """

    name: str
    prior_knowledge: dict[str, Any] = field(default_factory=dict)
    received_information: dict[str, Any] = field(default_factory=dict)

    def knowledge(self) -> dict[str, Any]:
        """Combine prior knowledge and received disclosures."""

        return {
            **self.prior_knowledge,
            **self.received_information,
        }


# ============================================================
# Synthetic patient profile
# ============================================================

def generate_synthetic_patient() -> dict[str, Any]:
    """
    Generate a fictional longitudinal health profile.

    No real patient information or external dataset is used.
    """

    return {
        "patient_id": SYNTHETIC_PATIENT_ID,
        "age": 58,
        "systolic_blood_pressure": 146,
        "resting_heart_rate": 84,
        "weekly_activity_minutes": 90,
        "average_sleep_hours": 5.8,
    }


# ============================================================
# Simplified health-data processing
# ============================================================

def derive_health_indicator(
    patient_data: dict[str, Any],
) -> dict[str, Any]:
    """
    Produce a simplified illustrative health indicator.

    This is a demonstration of data derivation and is NOT a
    validated clinical prediction or diagnostic model.
    """

    elevated_bp = patient_data["systolic_blood_pressure"] >= 140

    limited_activity = (
        patient_data["weekly_activity_minutes"] < 150
    )

    flagged_factors = []

    if elevated_bp:
        flagged_factors.append("elevated_systolic_bp")

    if limited_activity:
        flagged_factors.append("limited_weekly_activity")

    if len(flagged_factors) == 2:
        summary = "Multiple illustrative indicators flagged"
    elif len(flagged_factors) == 1:
        summary = "One illustrative indicator flagged"
    else:
        summary = "No illustrative indicators flagged"

    return {
        "derived_indicator": summary,
        "flagged_factors": flagged_factors,
        "model_type": "Illustrative rule-based demonstration",
    }


# ============================================================
# Provenance tracking
# ============================================================

def create_provenance_event(
    event_number: int,
    operation: str,
    description: str,
    source: str,
    destination: str,
) -> ProvenanceEvent:
    """Create a deterministic provenance event."""

    return ProvenanceEvent(
        event_id=f"EVT-{event_number:03d}",
        operation=operation,
        timestamp=(
            DEMO_START_TIME + timedelta(minutes=event_number * 5)
        ),
        description=description,
        source=source,
        destination=destination,
    )


# ============================================================
# Information disclosure
# ============================================================

def disclose_information(
    recipient: Recipient,
    information: dict[str, Any],
    event: ProvenanceEvent,
) -> None:
    """
    Simulate a disclosure to a recipient.

    This function illustrates disclosure history only.
    It does not implement authorization enforcement.
    """

    recipient.received_information.update(information)

    print(f"\nDisclosure to: {recipient.name}")

    for attribute, value in information.items():
        print(f"  {attribute}: {value}")

    event.display()


# ============================================================
# Illustrative recipient-aware inference
# ============================================================

def analyze_recipient_knowledge(
    recipient: Recipient,
) -> list[str]:
    """
    Apply simple illustrative inference rules to the information
    known by a recipient.

    These rules demonstrate how previously known and newly
    disclosed information can be combined.

    They are NOT a formal privacy-leakage estimator.
    """

    knowledge = recipient.knowledge()
    inferences = []

    blood_pressure = knowledge.get("systolic_blood_pressure")

    if blood_pressure is not None and blood_pressure >= 140:
        inferences.append(
            "The recipient can identify an elevated "
            "systolic blood-pressure indicator."
        )

    activity = knowledge.get("weekly_activity_minutes")

    if activity is not None and activity < 150:
        inferences.append(
            "The recipient can identify limited weekly "
            "physical activity in this synthetic profile."
        )

    if (
        blood_pressure is not None
        and blood_pressure >= 140
        and activity is not None
        and activity < 150
    ):
        inferences.append(
            "By combining the two attributes, the recipient "
            "can identify multiple flagged indicators."
        )

    age_band = knowledge.get("age_band")

    if age_band is not None and blood_pressure is not None:
        inferences.append(
            f"The recipient can associate the blood-pressure "
            f"information with the previously known age band "
            f"({age_band})."
        )

    return inferences


def display_recipient_knowledge(recipient: Recipient) -> None:
    """Display the recipient's accumulated knowledge."""

    print(f"\nRecipient: {recipient.name}")

    print("\n  Previously known information:")

    if recipient.prior_knowledge:
        for key, value in recipient.prior_knowledge.items():
            print(f"    - {key}: {value}")
    else:
        print("    - None")

    print("\n  Information received during the demonstration:")

    if recipient.received_information:
        for key, value in recipient.received_information.items():
            print(f"    - {key}: {value}")
    else:
        print("    - None")

    print("\n  Illustrative inferences:")

    inferences = analyze_recipient_knowledge(recipient)

    if inferences:
        for inference in inferences:
            print(f"    - {inference}")
    else:
        print("    - No inference generated by the demonstration rules.")


# ============================================================
# Main demonstration
# ============================================================

def main() -> None:
    """Execute the complete synthetic health-data lifecycle."""

    print("=" * 72)
    print(f"{PROJECT_NAME} - SYNTHETIC LIFECYCLE DEMONSTRATION")
    print("=" * 72)

    print(
        "\nThis demonstration uses fictional data and simplified "
        "inference rules."
    )

    print(
        "It illustrates research concepts, not a completed "
        "privacy-protection implementation."
    )

    # --------------------------------------------------------
    # Stage 1: Generate synthetic health data
    # --------------------------------------------------------

    print("\n\n[STAGE 1] SYNTHETIC PATIENT HEALTH DATA")
    print("-" * 72)

    patient_data = generate_synthetic_patient()

    for key, value in patient_data.items():
        print(f"{key}: {value}")

    provenance = []

    provenance.append(
        create_provenance_event(
            event_number=1,
            operation="synthetic_data_generation",
            description="Generation of a fictional longitudinal "
                        "health profile.",
            source="Synthetic data generator",
            destination="TwinSeal demonstration",
        )
    )

    # --------------------------------------------------------
    # Stage 2: Derive a health-related result
    # --------------------------------------------------------

    print("\n\n[STAGE 2] DERIVED HEALTH INFORMATION")
    print("-" * 72)

    derived_result = derive_health_indicator(patient_data)

    print(
        "Derived indicator:",
        derived_result["derived_indicator"],
    )

    print(
        "Flagged factors:",
        derived_result["flagged_factors"],
    )

    print(
        "Processing approach:",
        derived_result["model_type"],
    )

    provenance.append(
        create_provenance_event(
            event_number=2,
            operation="health_data_analysis",
            description="Derivation of an illustrative health indicator "
                        "from synthetic patient attributes.",
            source="Synthetic patient health data",
            destination="TwinSeal demonstration",
        )
    )

    # --------------------------------------------------------
    # Stage 3: Define recipients and their prior knowledge
    # --------------------------------------------------------

    print("\n\n[STAGE 3] RECIPIENT PROFILES")
    print("-" * 72)

    research_partner = Recipient(
        name="Research Partner",
        prior_knowledge={
            "age_band": "55-64",
        },
    )

    wellness_service = Recipient(
        name="Wellness Service",
        prior_knowledge={
            "weekly_activity_minutes": 90,
        },
    )

    recipients = [research_partner, wellness_service]

    for recipient in recipients:
        print(f"\n{recipient.name}")
        print(f"  Prior knowledge: {recipient.prior_knowledge}")

    # --------------------------------------------------------
    # Stage 4: First disclosure
    # --------------------------------------------------------

    print("\n\n[STAGE 4] FIRST DISCLOSURE")
    print("-" * 72)

    print(
        "\nThe research partner receives the synthetic "
        "systolic blood-pressure measurement."
    )

    disclose_information(
        recipient=research_partner,
        information={
            "systolic_blood_pressure":
                patient_data["systolic_blood_pressure"],
        },
        event=create_provenance_event(
            event_number=3,
            operation="information_disclosure",
            description="Disclosure of a blood-pressure measurement.",
            source="TwinSeal demonstration",
            destination=research_partner.name,
        ),
    )

    display_recipient_knowledge(research_partner)

    # --------------------------------------------------------
    # Stage 5: Successive disclosure
    # --------------------------------------------------------

    print("\n\n[STAGE 5] SUCCESSIVE DISCLOSURE")
    print("-" * 72)

    print(
        "\nThe research partner subsequently receives "
        "the weekly physical-activity measurement."
    )

    disclose_information(
        recipient=research_partner,
        information={
            "weekly_activity_minutes":
                patient_data["weekly_activity_minutes"],
        },
        event=create_provenance_event(
            event_number=4,
            operation="information_disclosure",
            description="Disclosure of a weekly physical-activity measurement.",
            source="TwinSeal demonstration",
            destination=research_partner.name,
        ),
    )

    display_recipient_knowledge(research_partner)

    # --------------------------------------------------------
    # Stage 6: Disclosure to a different recipient
    # --------------------------------------------------------

    print("\n\n[STAGE 6] DISCLOSURE TO ANOTHER RECIPIENT")
    print("-" * 72)

    print(
        "\nThe wellness service receives the derived health indicator."
    )

    disclose_information(
        recipient=wellness_service,
        information={
            "derived_indicator":
                derived_result["derived_indicator"],
            "flagged_factors":
                derived_result["flagged_factors"],
        },
        event=create_provenance_event(
            event_number=5,
            operation="derived_information_disclosure",
            description="Disclosure of an illustrative derived result.",
            source="TwinSeal demonstration",
            destination=wellness_service.name,
        ),
    )

    display_recipient_knowledge(wellness_service)

    # --------------------------------------------------------
    # Stage 7: Provenance summary
    # --------------------------------------------------------

    print("\n\n[STAGE 7] PROCESSING AND DISCLOSURE HISTORY")
    print("-" * 72)

    for event in provenance:
        event.display()

    # --------------------------------------------------------
    # Final summary
    # --------------------------------------------------------

    print("\n\n[DEMONSTRATION SUMMARY]")
    print("-" * 72)

    print("Synthetic patient profile: Generated")
    print("Derived health information: Produced")
    print("Processing provenance: Recorded")
    print("Recipient-specific disclosure histories: Illustrated")
    print("Successive information disclosures: Demonstrated")
    print("Recipient-dependent inference: Illustrated")

    print("\n" + "=" * 72)
    print("END OF TWINSEAL SYNTHETIC DEMONSTRATION")
    print("=" * 72)

    print(
        "\nResearch note: The demonstrated inferences are based on "
        "predefined illustrative rules. They do not quantify actual "
        "privacy leakage or establish a formal privacy guarantee."
    )


if __name__ == "__main__":
    main()
