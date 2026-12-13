import os
from dotenv import load_dotenv
import zeroruntime
from zeroruntime import Agent, Pipeline, RemoteAgent, RemoteAgentError, function_tool
from zeroruntime.inference import CartesiaTTS, DeepgramSTT, GoogleLLM

load_dotenv()


class BookingAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            name="booking",
            instructions="You book trips. Ask where and when they'd like to go.",
            pipeline=Pipeline(
                stt=DeepgramSTT(),
                llm=GoogleLLM(),
                tts=CartesiaTTS(),
            ),
        )

    @function_tool
    async def transfer_to_front_desk(self):
        """The booking is done."""
        try:
            return await self.transfer_to(RemoteAgent("front_desk"), reason="booking finished")
        except RemoteAgentError:
            await self.session.say("Sorry, I couldn't transfer you back to the front desk.", add_to_chat_context=False)
            return {"transferred": False}


if __name__ == "__main__":
    os.environ.setdefault("ZERORUNTIME_AGENT_ID", "booking")
    zeroruntime.serve(BookingAgent)