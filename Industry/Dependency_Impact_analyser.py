class DependencyImpactAnalyser:
    def calculate_impact(self,loads):
        n = len(loads)
        impact = [1]*n

        prefix = 1
        for i in range(n):
            impact[i]=prefix
            prefix*=loads[i]

        suffix = 1
        for i in range(n-1,-1,-1):
            impact[i]*=suffix
            suffix*=loads[i]


        return impact


def main():

    services = ["API Gateway", "Auth", "Payments", "Orders"]
    loads = [10,20,30,40]

    analyser = DependencyImpactAnalyser()
    impact = analyser.calculate_impact(loads)

    print("Service Dependency Impact")
    print("-------------------------")

    for service,value in zip(services,impact):
        print(f"{service}:{value}")

if __name__=="__main__":
    main()


