"""Optional memory enrichment must not be able to abort a chat request."""

from src.chat_processor import ChatProcessor


class _BrokenMemory:
    def load(self, owner=None):
        raise RuntimeError("memory store unavailable")


def test_memory_load_failure_keeps_system_preface_and_continues():
    processor = ChatProcessor(_BrokenMemory(), None)

    preface, rag_sources, web_sources = processor.build_context_preface(
        message="Tell me something useful.",
        session=None,
        use_memory=True,
        use_rag=False,
        use_web=False,
        preset_system_prompt="Base instructions",
    )

    assert [m["role"] for m in preface] == ["system", "system"]
    assert preface[0]["content"] == "Base instructions"
    assert all("memory" not in str(m.get("metadata", {}).get("source", "")).lower()
               for m in preface)
    assert processor._last_used_memories == []
    assert rag_sources == []
    assert web_sources == []


def test_memory_retrieval_failure_rolls_back_partial_memory_block(monkeypatch):
    class Memory:
        def load(self, owner=None):
            return [
                {"id": "p1", "text": "Pinned fact", "category": "fact", "pinned": True},
                {"id": "e1", "text": "Extended fact", "category": "fact", "pinned": False},
            ]

    processor = ChatProcessor(Memory(), None)
    monkeypatch.setattr(processor, "_select_pinned_memories", lambda message, pinned: pinned)
    monkeypatch.setattr(processor, "_hybrid_retrieve", lambda *args, **kwargs: (_ for _ in ()).throw(
        RuntimeError("vector retrieval failed")
    ))

    preface, _, _ = processor.build_context_preface(
        message="Recall the facts.",
        session=None,
        use_memory=True,
        use_rag=False,
        use_web=False,
        preset_system_prompt="Base instructions",
    )

    assert [m["role"] for m in preface] == ["system", "system"]
    assert processor._last_used_memories == []
