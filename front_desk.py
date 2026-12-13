import os
from dotenv import load_dotenv
import zeroruntime
from zeroruntime import Agent, Pipeline, RemoteAgent, RemoteAgentError, function_tool
from zeroruntime.inference import CartesiaTTS, DeepgramSTT, GoogleLLM

load_dotenv()


class FrontDesk(Agent):
    def __init__(self) -> None:
        super().__init__(
            name="front_desk",
            instructions="Help route callers to booking or answer general questions.",
            pipeline=Pipeline(
                stt=DeepgramSTT(),
                llm=GoogleLLM(),
                tts=CartesiaTTS(),
            ),
        )

    async def on_enter(self, reason: str):
        if reason == "call started":
            await self.session.reply("Greet the caller and ask what brings them in.")
        else:
            await self.session.reply("Welcome them back and ask if there's anything else.")

    @function_tool
    async def transfer_to_booking(self, summary: str):
        """Hand the caller to our booking team.

        Args:
            summary: What they'd like to book, in a few words.
        """
        await self.session.say("Sure, let me get you over to our booking team.", add_to_chat_context=False)
        try:
            return await self.transfer_to(RemoteAgent("booking"), reason=summary)
        except RemoteAgentError:
            await self.session.say("Sorry, our booking team isn't available right now.", add_to_chat_context=False)
            return {"transferred": False, "note": "Booking is unavailable. Offer to help another way."}


if __name__ == "__main__":
    os.environ.setdefault("ZERORUNTIME_AGENT_ID", "front_desk")
    zeroruntime.serve(FrontDesk)