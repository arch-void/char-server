from abc import ABC, abstractmethod

from apps.conversations.enums import ModelFamily


class MessageFormatter(ABC):
    """Abstract base class for message formatters."""
    
    @abstractmethod
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message according to the model's chat template.
        
        Args:
            role: The role of the message (e.g., 'user', 'assistant', 'system')
            content: The content of the message
            
        Returns:
            Formatted string for the message
        """
        pass


class GemmaFormatter(MessageFormatter):
    """Formatter for Gemma model family."""
    
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message for Gemma models.
        
        Gemma format:
        <start_of_turn>user
        {user message}<end_of_turn>
        <start_of_turn>model
        {assistant message}<end_of_turn>
        """
        # Map common role names to Gemma's format
        if role in ["user", "human", "system"]:
            return f"<start_of_turn>user\n{content}<end_of_turn>"
        elif role in ["assistant", "model", "bot"]:
            return f"<start_of_turn>model\n{content}<end_of_turn>"
        else:
            return f"<start_of_turn>user\n{content}<end_of_turn>"


class LlamaFormatter(MessageFormatter):
    """Formatter for Llama model family."""
    
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message for Llama models.
        
        Llama format (Llama 2/3):
        <s>[INST] {user message} [/INST] {assistant message} </s>
        """
        if role in ["user", "human"]:
            return f"<s>[INST] {content} [/INST]"
        elif role in ["assistant", "bot", "model"]:
            return f" {content} </s>"
        elif role == "system":
            return f"<s>[INST] <<SYS>>\n{content}\n<</SYS>>\n\n"
        else:
            return f"<s>[INST] {content} [/INST]"


class MistralFormatter(MessageFormatter):
    """Formatter for Mistral model family."""
    
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message for Mistral models.
        
        Mistral format:
        <s>[INST] {user message} [/INST] {assistant message}</s>
        """
        if role in ["user", "human"]:
            return f"<s>[INST] {content} [/INST]"
        elif role in ["assistant", "bot", "model"]:
            return f" {content}</s>"
        elif role == "system":
            return f"<s>[INST] {content} [/INST]"
        else:
            return f"<s>[INST] {content} [/INST]"


class PhiFormatter(MessageFormatter):
    """Formatter for Phi model family (Microsoft)."""
    
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message for Phi models.
        
        Phi format:
        <|system|>
        {system message}<|end|>
        <|user|>
        {user message}<|end|>
        <|assistant|>
        {assistant message}<|end|>
        """
        # Map role names to Phi format
        if role == "system":
            return f"<|system|>\n{content}<|end|>"
        elif role in ["user", "human"]:
            return f"<|user|>\n{content}<|end|>"
        elif role in ["assistant", "bot", "model"]:
            return f"<|assistant|>\n{content}<|end|>"
        else:
            return f"<|user|>\n{content}<|end|>"


class QwenFormatter(MessageFormatter):
    """Formatter for Qwen model family (Alibaba)."""
    
    def format_message(self, role: str, char_name: str, content: str) -> str:
        """
        Format a single message for Qwen models.
        
        Qwen format:
        <|im_start|>system
        {system message}<|im_end|>
        <|im_start|>user
        {user message}<|im_end|>
        <|im_start|>assistant
        {assistant message}<|im_end|>
        """
        # Map role names
        if role == "system":
            return f"<|im_start|>system\n{content}<|im_end|>"
        elif role in ["user", "human"]:
            return f"<|im_start|>user\n{char_name}: {content}<|im_end|>"
        else:
            return f"<|im_start|>assistant \n{char_name}: {content}<|im_end|>"
        

class GPTFormatter(MessageFormatter):

    def format_message(self, role: str, char_name: str, content: str) -> str:
        return content


class FormatterFactory:
    """
    Factory class for creating message formatters based on model family.
    
    Usage:
        formatter = FormatterFactory.create_formatter(ModelFamily.GEMMA)
        formatted_text = formatter.format_messages(messages)
    """
    
    _formatters = {
        ModelFamily.GEMMA: GemmaFormatter,
        ModelFamily.LLAMA: LlamaFormatter,
        ModelFamily.MISTRAL: MistralFormatter,
        ModelFamily.PHI: PhiFormatter,
        ModelFamily.QWEN: QwenFormatter,
        ModelFamily.GPT: GPTFormatter,  # Assuming GPTFormatter is defined elsewhere
    }
    
    @classmethod
    def create_formatter(cls, model_family: ModelFamily) -> MessageFormatter:
        """
        Create a formatter for the specified model family.
        
        Args:
            model_family: The model family enum value
            
        Returns:
            An instance of the appropriate MessageFormatter
            
        Raises:
            ValueError: If the model family is not supported
        """
        formatter_class = cls._formatters.get(model_family)
        
        if formatter_class is None:
            supported = ", ".join([f.value for f in ModelFamily])
            raise ValueError(
                f"Unsupported model family: {model_family.value}. "
                f"Supported families: {supported}"
            )
        
        return formatter_class()
    
    @classmethod
    def create_formatter_by_name(cls, model_family_name: str) -> MessageFormatter:
        """
        Create a formatter using a string name.
        
        Args:
            model_family_name: String name of the model family (e.g., "gemma", "llama")
            
        Returns:
            An instance of the appropriate MessageFormatter
            
        Raises:
            ValueError: If the model family name is not recognized
        """
        try:
            model_family = ModelFamily(model_family_name.lower())
            return cls.create_formatter(model_family)
        except ValueError:
            supported = ", ".join([f.value for f in ModelFamily])
            raise ValueError(
                f"Unsupported model family: {model_family_name}. "
                f"Supported families: {supported}"
            )