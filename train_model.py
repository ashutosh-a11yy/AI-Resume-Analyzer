from backend.ml.model_trainer import ModelTrainer

if __name__ == '__main__':
    print("🚀 Training Resume Classifier Model...")
    trainer = ModelTrainer()
    acc, report = trainer.train()
    trainer.save()
    print(f"\n✅ Training complete! Accuracy: {acc:.2%}")
    print(report)