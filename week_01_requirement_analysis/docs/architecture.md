# System Architecture - Customer Churn Prediction System

```
[Subscriber Account CSV] ---> [Feature Scaling & Contract Encoder] ---> [Churn Probability Engine]
                                                                                  |
                                                                                  v
[Retention Advisor Dashboard] <---> [FastAPI Endpoints (/predict-churn)]
```
